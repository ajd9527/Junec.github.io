import os
import subprocess
import sys

# 设置目标路径（你想删除的敏感文件或目录）
TARGET_PATH = "libs/twikoo"
REPO_PATH = os.getcwd()  # 当前目录作为 Git 仓库路径
BRANCH = "main"

def run_cmd(cmd, check=True, cwd=None):
    """执行 shell 命令并检查错误"""
    print("[执行命令]:", " ".join(cmd))
    result = subprocess.run(cmd, check=check, cwd=cwd)
    return result.returncode == 0

def confirm_action(message):
    """确认是否继续执行危险操作"""
    response = input(f"{message} [y/N]: ").strip().lower()
    if response != 'y':
        print("操作已取消。")
        sys.exit(0)

def clean_sensitive_file_from_history():
    print(f"当前工作目录: {REPO_PATH}")
    
    print("🔍 检查当前 Git 仓库状态...")
    os.chdir(REPO_PATH)
    run_cmd(["git", "status"])

    print(f"\n🧹 正在从 Git 历史中彻底清除路径: {TARGET_PATH}")
    confirm_action("⚠️ 此操作将重写 Git 提交历史。确认继续?")

    try:
        # 使用 git filter-repo 彻底删除文件历史
        run_cmd(["git", "filter-repo", "--path", TARGET_PATH, "--invert-paths"])

        print(f"\n🔁 正在拉取远程分支并强制推送到 {BRANCH}")
        run_cmd(["git", "fetch", "origin"])
        run_cmd(["git", "push", "--force", "origin", f"HEAD:{BRANCH}"])

        print("\n✅ Git 历史已清理并强制推送成功。敏感文件信息不再保留。")
    except subprocess.CalledProcessError as e:
        print(f"❌ Git 处理过程中出错: {e}")
        sys.exit(1)

if __name__ == "__main__":
    clean_sensitive_file_from_history()

