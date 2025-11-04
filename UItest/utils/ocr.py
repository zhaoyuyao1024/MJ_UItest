import easyocr
import re
import numpy as np
from PIL import Image
import io
import os
import ast
import cv2

# 配置模型路径
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
model_dir = os.path.join(project_root, 'OCRmodel', 'model')

# 初始化EasyOCR识别器
reader = easyocr.Reader(
    ['en'],  # 支持英文
    model_storage_directory=model_dir,  # 使用本地模型
    detect_network='craft'  # 使用CRAFT检测网络
)

def preprocess_variants(img_np: np.ndarray) -> list[np.ndarray]:
    """
    图像预处理：生成多个优化版本以提高OCR识别率
    包含：灰度化、去噪、二值化、形态学处理、轻微旋转
    """
    if len(img_np.shape) == 3:
        gray = cv2.cvtColor(img_np, cv2.COLOR_RGB2GRAY)
    else:
        gray = img_np.copy()

    # 针对小数字优化：使用更小的滤波窗口和阈值
    denoise = cv2.bilateralFilter(gray, d=3, sigmaColor=30, sigmaSpace=30)
    
    # 针对小字体优化：使用更小的自适应阈值窗口
    bin_img = cv2.adaptiveThreshold(
        denoise, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        15, 2  # 窗口从31改为15，常数从5改为2
    )

    # 针对小数字优化：使用更小的形态学核
    kernel_small = np.ones((1, 1), np.uint8)
    kernel_medium = np.ones((2, 2), np.uint8)
    
    # 轻微膨胀和腐蚀，避免过度处理
    dil = cv2.dilate(bin_img, kernel_small, iterations=1)
    ero = cv2.erode(bin_img, kernel_small, iterations=1)
    close = cv2.morphologyEx(bin_img, cv2.MORPH_CLOSE, kernel_medium, iterations=1)
    
    # 添加高斯模糊版本，有助于处理模糊的验证码
    gaussian = cv2.GaussianBlur(gray, (3, 3), 0)
    gaussian_bin = cv2.adaptiveThreshold(
        gaussian, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        15, 2
    )

    variants = [gray, bin_img, dil, ero, close, gaussian_bin]

    def rotate(img: np.ndarray, angle: float) -> np.ndarray:
        h, w = img.shape[:2]
        M = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1.0)
        return cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

    # 针对10以内数字算式，减少旋转角度范围
    angles = [-2, -1, 0, 1, 2]  # 从±3度改为±2度
    rotated = []
    for v in variants:
        for a in angles:
            rotated.append(rotate(v, a))

    return rotated

def clean_expr(text: str) -> str:
    """
    清理和规范化OCR识别的文本
    统一运算符符号，处理常见字符混淆，移除无关字符
    """
    # 针对10以内数字算式的常见误识别进行优化
    text = re.sub(r'[^0-9+\-*/x×÷=?() ]', '', text)
    
    # 统一运算符
    text = text.replace('x', '*').replace('×', '*').replace('÷', '/')
    
    # 针对10以内数字算式的常见混淆字符
    text = text.replace('O', '0').replace('o', '0')  # O/o -> 0
    text = text.replace('l', '1').replace('I', '1').replace('|', '1')  # l/I/| -> 1
    text = text.replace('S', '5').replace('s', '5')  # S/s -> 5
    text = text.replace('G', '6').replace('g', '9')  # G -> 6, g -> 9
    text = text.replace('B', '8').replace('b', '8')  # B/b -> 8
    text = text.replace('Z', '2').replace('z', '2')  # Z/z -> 2
    text = text.replace('(', '/').replace(')', '/')  # () -> /
    
    # 移除等号和问号，保留纯算式
    text = text.replace('?', '').replace('=', '').strip()
    
    # 针对10以内数字算式的额外清理
    text = re.sub(r'\s+', '', text)  # 移除所有空格
    
    # 移除末尾的运算符号（+、-、*、/）
    text = re.sub(r'[+\-*/]+$', '', text)
    
    return text

class SafeEvaluator(ast.NodeVisitor):
    """
    安全的数学表达式求值器
    仅支持四则运算和一元正负号，防止代码注入
    """
    def visit(self, node):
        """验证节点类型是否安全，只允许数学运算相关节点"""
        if not isinstance(
            node,
            (
                ast.Expression, ast.BinOp, ast.UnaryOp,
                ast.Num, ast.Constant,
                ast.Add, ast.Sub, ast.Mult, ast.Div,
                ast.USub, ast.UAdd,
            ),
        ):
            raise ValueError('Unsupported expression')
        return super().visit(node)

    def visit_Expression(self, node):
        """访问表达式节点的主体"""
        return self.visit(node.body)

    def visit_Num(self, node):
        """访问数字节点，返回数值"""
        return node.n

    def visit_Constant(self, node):
        """访问常量节点，只允许数字类型"""
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError('Unsupported constant')

    def visit_UnaryOp(self, node):
        """访问一元运算符节点（正负号）"""
        val = self.visit(node.operand)
        if isinstance(node.op, ast.UAdd):
            return +val
        if isinstance(node.op, ast.USub):
            return -val
        raise ValueError('Unsupported unary op')

    def visit_BinOp(self, node):
        """访问二元运算符节点（加减乘除）"""
        left, right = self.visit(node.left), self.visit(node.right)
        if isinstance(node.op, ast.Add):
            return left + right
        if isinstance(node.op, ast.Sub):
            return left - right
        if isinstance(node.op, ast.Mult):
            return left * right
        if isinstance(node.op, ast.Div):
            return left / right
        raise ValueError('Unsupported binary op')

def safe_eval(expr: str) -> int:
    """
    安全计算数学表达式
    使用AST解析器，仅支持安全的数学运算，返回整数结果
    """
    expr = re.sub(r'[^0-9+\-*/(). ]', '', expr)
    tree = ast.parse(expr, mode='eval')
    result = SafeEvaluator().visit(tree)
    return int(round(result))


def recognize_math_captcha(img_element):
    """
    识别验证码中的数学算式并计算结果
    
    工作流程：
    1. 截取WebElement图像
    2. 多版本预处理优化
    3. OCR文本识别
    4. 文本清理和规范化
    5. 安全数学计算
    
    Args:
        img_element: Selenium WebElement，包含验证码图片
        
    Returns:
        int: 计算结果，识别失败返回None
    """
    # 1) 从元素截图为字节
    img_bytes = img_element.screenshot_as_png

    # 2) Bytes -> numpy
    img = Image.open(io.BytesIO(img_bytes))
    img_np = np.array(img)
    
    # 只处理图片靠左边50%-60%的部分，提高识别精度
    height, width = img_np.shape[:2]
    left_width = int(width * 0.62)
    img_np = img_np[:, :left_width]

    # 3) 针对10以内数字算式优化的预处理
    variants = preprocess_variants(img_np)

    best_text, best_score = '', -1.0
    all_candidates = []

    for v in variants:
        # 针对10以内数字算式，限制字符集并提高识别精度
        result = reader.readtext(
            v, 
            detail=1, 
            allowlist='0123456789+-*/x×÷=?',
            paragraph=True,  # 启用段落模式，提高连续文本识别
            width_ths=0.7,   # 放宽宽度阈值，适应小字体
            height_ths=0.7   # 放宽高度阈值，适应小字体
        )
        
        if not result:
            continue
            
        # 修复结果解析：EasyOCR返回格式可能是 (bbox, text, conf) 或 (bbox, text)
        try:
            if len(result[0]) == 3:  # (bbox, text, conf)
                text = ''.join([item[1] for item in result]).strip()
                avg_conf = float(np.mean([item[2] for item in result]))
            else:  # (bbox, text) 或其他格式
                text = ''.join([str(item[1]) if len(item) > 1 else str(item) for item in result]).strip()
                avg_conf = 0.5  # 默认置信度
        except (IndexError, TypeError):
            # 如果解析失败，尝试直接处理
            text = str(result).strip()
            avg_conf = 0.3
            
        cleaned = clean_expr(text)
        
        if not cleaned:
            continue
            

            
        all_candidates.append((cleaned, avg_conf))
        
        if avg_conf > best_score:
            best_text, best_score = cleaned, avg_conf

    # 如果没有找到有效候选，尝试从所有候选中选择最可能的
    if not best_text and all_candidates:
        # 按置信度排序，选择最高的
        all_candidates.sort(key=lambda x: x[1], reverse=True)
        best_text = all_candidates[0][0]
        print(f"使用备选方案: {best_text}")

    # 调试输出识别出的表达式
    print(f"识别结果: {best_text}")

    if not best_text:
        return None

    # 4) 安全求值
    try:
        value = safe_eval(best_text)
        print(f"计算结果: {value}")
        return value
    except Exception as e:
        print(f"计算错误: {e}")
        return None


