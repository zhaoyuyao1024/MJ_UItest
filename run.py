import os
import sys
import subprocess
import traceback
from pathlib import Path
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import yaml


def send_email_on_failure(results):
    """
    当测试失败时发送邮件通知。
    
    Args:
        results: 测试结果列表，包含所有测试文件的执行状态
    """
    # 检查是否有失败的测试
    failed_tests = [r for r in results if r['status'] == 'FAIL']
    if not failed_tests:
        print("\n✓ 所有测试通过，无需发送邮件")
        return True
    
    # 读取邮件配置
    project_root = Path(__file__).parent
    config_path = project_root / 'UItest' / 'utils' / 'config.yaml'
    
    try:
        with open(config_path, 'r', encoding='utf-8') as file:
            config = yaml.safe_load(file)
        
        email_config = config.get('EMAIL', {})
        
        # 检查必需的配置
        required_keys = ['SMTP_HOST', 'SMTP_PORT', 'USER', 'PASSWORD', 'TO']
        missing_keys = [key for key in required_keys if not email_config.get(key)]
        
        if missing_keys:
            print(f"\n✗ 邮件配置不完整，缺少: {', '.join(missing_keys)}")
            print("✗ 跳过邮件发送")
            return False
        
        # 准备邮件内容
        msg = MIMEMultipart()
        msg['From'] = email_config['USER']
        
        # 处理收件人，支持单个邮箱或邮箱列表
        to_email = email_config['TO']
        if isinstance(to_email, list):
            to_email_str = ','.join(to_email)
        else:
            to_email_str = to_email
        
        msg['To'] = to_email_str
        msg['Subject'] = f"UI自动化测试失败通知 - {len(failed_tests)}个测试失败"
        
        # 统计信息
        total_tests = len(results)
        passed_tests = len([r for r in results if r['status'] == 'PASS'])
        failed_tests_count = len(failed_tests)
        skipped_tests = len([r for r in results if r['status'] == 'SKIP'])
        
        # 构建邮件正文
        body_lines = [
            f"UI自动化测试执行完成, 发现 {failed_tests_count} 个测试失败。",
            "",
            f"测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "",
            "=" * 80,
            "测试统计",
            "=" * 80,
            f"总计: {total_tests} 个测试文件",
            f"通过: {passed_tests} 个",
            f"失败: {failed_tests_count} 个",
            f"跳过: {skipped_tests} 个",
            "",
            "=" * 80,
            "失败的测试详情",
            "=" * 80,
        ]
        
        for i, test in enumerate(failed_tests, 1):
            body_lines.append(f"\n{i}. {test['file']}")
            if test['error']:
                body_lines.append(f"   错误信息: {test['error']}")
        
        body_lines.append("")
        body_lines.append("=" * 80)
        body_lines.append("请及时检查并修复失败的测试用例。")
        
        body = "\n".join(body_lines)
        msg.attach(MIMEText(body, 'plain', 'utf-8'))
        
        # 发送邮件
        try:
            smtp_host = email_config['SMTP_HOST']
            smtp_port = email_config['SMTP_PORT']
            use_ssl = email_config.get('USE_SSL', True)
            
            if use_ssl:
                server = smtplib.SMTP_SSL(smtp_host, smtp_port)
                print("\n✓ 使用SSL连接邮箱服务器")
            else:
                server = smtplib.SMTP(smtp_host, smtp_port)
                server.starttls()
                print("\n✓ 使用TLS连接邮箱服务器")
            
            server.login(email_config['USER'], email_config['PASSWORD'])
            text = msg.as_string()
            
            # 发送邮件，支持多个收件人
            recipients = to_email if isinstance(to_email, list) else [to_email]
            server.sendmail(email_config['USER'], recipients, text)
            server.quit()
            
            print(f"✓ 邮件发送成功到: {to_email_str}")
            return True
            
        except smtplib.SMTPAuthenticationError as e:
            print(f"✗ 邮件认证失败: {str(e)}")
            print("✗ 请检查邮箱地址和授权码是否正确")
            return False
            
        except smtplib.SMTPConnectError as e:
            print(f"✗ SMTP连接失败: {str(e)}")
            print("✗ 请检查SMTP服务器地址和端口是否正确")
            return False
            
        except Exception as e:
            print(f"✗ 邮件发送失败: {str(e)}")
            print(f"✗ 错误类型: {type(e).__name__}")
            return False
            
    except FileNotFoundError:
        print(f"\n✗ 配置文件不存在: {config_path}")
        print("✗ 跳过邮件发送")
        return False
        
    except yaml.YAMLError as e:
        print(f"\n✗ 配置文件解析失败: {str(e)}")
        print("✗ 跳过邮件发送")
        return False
        
    except Exception as e:
        print(f"\n✗ 读取配置文件时出错: {str(e)}")
        print("✗ 跳过邮件发送")
        return False


def run_all_tests():
    """
    遍历 UItest/case 目录中的所有测试脚本并依次执行。
    
    该函数会递归搜索 UItest/case 目录下所有 .py 文件，并依次导入和执行它们。
    每个测试脚本的执行结果会被记录，最终输出执行摘要。
    """
    # 获取项目根目录
    project_root = Path(__file__).parent
    case_dir = project_root / 'UItest' / 'case'
    
    if not case_dir.exists():
        print(f"错误：测试目录不存在: {case_dir}")
        return
    
    # 收集所有测试文件
    test_files = []
    for root, dirs, files in os.walk(case_dir):
        for file in files:
            if file.startswith('test_') and file.endswith('.py'):
                test_files.append(os.path.join(root, file))
    
    if not test_files:
        print("未找到任何测试文件")
        return
    
    # 按路径排序，确保执行顺序一致
    test_files.sort()
    
    print(f"\n找到 {len(test_files)} 个测试文件，开始依次执行...\n")
    print("=" * 80)
    
    results = []
    for i, test_file in enumerate(test_files, 1):
        print(f"\n[{i}/{len(test_files)}] 执行: {test_file}")
        print("-" * 80)
        
        try:
            # 检查文件是否包含独立执行代码
            with open(test_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if 'if __name__ == \'__main__\'' in content or 'if __name__ == "__main__":' in content:
                # 设置环境变量，确保能找到 UItest 模块
                env = os.environ.copy()
                python_path = str(project_root)
                if 'PYTHONPATH' in env:
                    env['PYTHONPATH'] = python_path + os.pathsep + env['PYTHONPATH']
                else:
                    env['PYTHONPATH'] = python_path
                
                # 使用 subprocess 运行测试脚本
                result = subprocess.run(
                    [sys.executable, test_file],
                    capture_output=True,
                    text=True,
                    cwd=project_root,
                    env=env,
                    timeout=600  # 10分钟超时
                )
                
                # 输出脚本的输出
                if result.stdout:
                    print(result.stdout)
                if result.stderr:
                    print(result.stderr)
                
                if result.returncode == 0:
                    results.append({
                        'file': test_file,
                        'status': 'PASS',
                        'error': None,
                        'result': None
                    })
                    print(f"✓ 执行成功")
                else:
                    results.append({
                        'file': test_file,
                        'status': 'FAIL',
                        'error': f'退出码: {result.returncode}',
                        'result': None
                    })
                    print(f"✗ 执行失败: 退出码 {result.returncode}")
            else:
                print("ℹ 该模块无独立执行代码，跳过")
                results.append({
                    'file': test_file,
                    'status': 'SKIP',
                    'error': '无独立执行代码',
                    'result': None
                })
                
        except subprocess.TimeoutExpired:
            results.append({
                'file': test_file,
                'status': 'FAIL',
                'error': '执行超时',
                'result': None
            })
            print(f"✗ 执行超时")
        except Exception as e:
            error_msg = str(e)
            traceback_str = traceback.format_exc()
            results.append({
                'file': test_file,
                'status': 'FAIL',
                'error': error_msg,
                'result': None
            })
            print(f"✗ 执行失败: {error_msg}")
            if '--verbose' in sys.argv:
                print(traceback_str)
    
    # 输出执行摘要
    print("\n" + "=" * 80)
    print("\n执行摘要:")
    print("-" * 80)
    
    passed = sum(1 for r in results if r['status'] == 'PASS')
    failed = sum(1 for r in results if r['status'] == 'FAIL')
    skipped = sum(1 for r in results if r['status'] == 'SKIP')
    
    print(f"总计: {len(results)} 个测试文件")
    print(f"通过: {passed} 个")
    print(f"失败: {failed} 个")
    print(f"跳过: {skipped} 个")
    
    if failed > 0:
        print("\n失败的测试文件:")
        for r in results:
            if r['status'] == 'FAIL':
                print(f"  - {r['file']}: {r['error']}")
    
    print("=" * 80)
    
    return results


def main():
    """
    主函数：运行所有测试，如有失败则发送邮件通知
    """
    results = run_all_tests()
    
    # 如果有失败，尝试发送邮件
    if results:
        failed_count = sum(1 for r in results if r['status'] == 'FAIL')
        if failed_count > 0:
            print("\n" + "=" * 80)
            print("检测到测试失败，准备发送邮件通知...")
            send_email_on_failure(results)
    else:
        print("\n未获取到测试结果")


if __name__ == '__main__':
    main()