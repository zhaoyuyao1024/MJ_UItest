import os
import yaml
from datetime import datetime
from email.message import EmailMessage
from email.utils import formatdate
import smtplib


def load_config():
    """从同级目录的 config.yaml 加载配置，返回字典。"""
    cfg_path = os.path.join(os.path.dirname(__file__), 'config.yaml')
    with open(cfg_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)


def generate_html_report(results, report_dir):
    """根据测试结果生成精简版 HTML 报告，并返回报告文件路径。"""
    os.makedirs(report_dir, exist_ok=True)
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    report_path = os.path.join(report_dir, f'report_{timestamp}.html')

    total = len(results)
    passed = sum(1 for r in results if r['status'] == 'PASS')
    failed = total - passed

    rows = []
    for r in results:
        color = '#52c41a' if r['status'] == 'PASS' else '#ff4d4f'
        err_html = ''
        if r.get('error'):
            err_html = (
                "<pre style=\"white-space: pre-wrap; color:#a8071a; background:#fff1f0;"
                " padding:8px; border-radius:4px;\">" + str(r['error']) + "</pre>"
            )
        rows.append(
            f"<tr>"
            f"<td style='padding:8px;border:1px solid #f0f0f0'>{r['name']}</td>"
            f"<td style='padding:8px;border:1px solid #f0f0f0;color:{color};font-weight:600'>{r['status']}</td>"
            f"<td style='padding:8px;border:1px solid #f0f0f0'>{r['duration']} s</td>"
            f"</tr>"
            f"<tr><td colspan='3' style='border:1px solid #f0f0f0'>{err_html}</td></tr>"
        )

    html = f"""
<!doctype html>
<html lang=zh-CN>
<head>
  <meta charset=\"utf-8\" />
  <title>自动化测试报告</title>
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
  <style>
    body {{ font-family: -apple-system,BlinkMacSystemFont,Segoe UI,Roboto,Helvetica,Arial,PingFang SC,Microsoft YaHei,sans-serif; margin: 24px; color: #262626; }}
    .card {{ border:1px solid #f0f0f0; border-radius: 8px; overflow:hidden; box-shadow: 0 1px 3px rgba(0,0,0,0.04); }}
    .card-header {{ background:#fafafa; padding:12px 16px; font-weight:600; }}
    .card-body {{ padding: 16px; }}
    table {{ width:100%; border-collapse: collapse; }}
  </style>
  </head>
<body>
  <div class=\"card\">
    <div class=\"card-header\">自动化测试报告</div>
    <div class=\"card-body\">
      <p>执行时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}<br/>
         用例总数：{total}，通过：{passed}，失败：{failed}</p>
      <table>
        <thead>
          <tr>
            <th style='text-align:left;padding:8px;border:1px solid #f0f0f0'>用例</th>
            <th style='text-align:left;padding:8px;border:1px solid #f0f0f0'>结果</th>
            <th style='text-align:left;padding:8px;border:1px solid #f0f0f0'>耗时</th>
          </tr>
        </thead>
        <tbody>
          {''.join(rows)}
        </tbody>
      </table>
    </div>
  </div>
</body>
</html>
"""

    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(html)
    return report_path


def send_email_with_attachment(config, report_path, results):
    """使用配置的 SMTP 将 HTML 报告作为附件发送，发送成功返回 True。"""
    email_cfg = (config or {}).get('EMAIL', {})
    smtp_host = email_cfg.get('SMTP_HOST')
    smtp_port = int(email_cfg.get('SMTP_PORT', 465))
    use_ssl = bool(email_cfg.get('USE_SSL', True))
    user = email_cfg.get('USER')
    password = email_cfg.get('PASSWORD')
    to_list = email_cfg.get('TO') or []

    if not (smtp_host and user and password and to_list):
        print('邮件配置不完整，已跳过发送。请在 config.yaml 的 EMAIL 下配置 SMTP_HOST/USER/PASSWORD/TO')
        return False

    subject = '自动化测试报告'
    total = len(results)
    passed = sum(1 for r in results if r['status'] == 'PASS')
    failed = total - passed
    body = f"执行时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n用例总数：{total}，通过：{passed}，失败：{failed}"

    msg = EmailMessage()
    msg['From'] = user
    msg['To'] = ','.join(to_list)
    msg['Date'] = formatdate(localtime=True)
    msg['Subject'] = subject
    msg.set_content(body)

    with open(report_path, 'rb') as f:
        data = f.read()
    filename = os.path.basename(report_path)
    msg.add_attachment(data, maintype='text', subtype='html', filename=filename)

    try:
        if use_ssl:
            with smtplib.SMTP_SSL(smtp_host, smtp_port) as server:
                server.login(user, password)
                server.send_message(msg)
        else:
            with smtplib.SMTP(smtp_host, smtp_port) as server:
                server.starttls()
                server.login(user, password)
                server.send_message(msg)
        print('测试报告邮件发送成功')
        return True
    except Exception as e:
        print(f'发送邮件失败: {e}')
        return False


