import os
import shutil
import subprocess
from pathlib import Path

# 1. 删除 .deploy_git 目录避免敏感信息残留
def clean_deploy_folder():
    deploy_path = Path('.deploy_git')
    if deploy_path.exists():
        print("[+] Cleaning .deploy_git folder...")
        shutil.rmtree(deploy_path)

# 2. 清理 public/libs/twikoo 中的敏感 JS 文件
def clean_twikoo_config():
    twikoo_js_path = Path('public/libs/twikoo/twikoo.all.min.js')
    if twikoo_js_path.exists():
        print(f"[+] Cleaning sensitive data in {twikoo_js_path}...")
        with open(twikoo_js_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        # 假设敏感信息在第2行，用注释代替
        if len(lines) > 2:
            lines[1] = '// Secret removed for safe deployment\n'
        with open(twikoo_js_path, 'w', encoding='utf-8') as f:
            f.writelines(lines)

# 3. Hexo 清理 & 生成
def run_hexo():
    print("[+] Running hexo clean...")
    subprocess.run(['hexo', 'clean'], check=True)

    print("[+] Running hexo generate...")
    subprocess.run(['hexo', 'generate'], check=True)

# 4. Hexo 部署
def run_hexo_deploy():
    print("[+] Deploying with hexo deploy...")
    subprocess.run(['hexo', 'deploy'], check=True)

# 主流程
def main():
    try:
        clean_deploy_folder()
        clean_twikoo_config()
        run_hexo()
        run_hexo_deploy()
        print("[✅] Deployment completed safely.")
    except Exception as e:
        print(f"[❌] Deployment failed: {e}")

if __name__ == "__main__":
    main()

