#!/bin/bash
# Git 初始化脚本

cd "$(dirname "$0")"

# 初始化 Git（如果还没有）
if [ ! -d .git ]; then
    git init
    echo "✓ Git 已初始化"
fi

# 检查远程仓库
REMOTE=$(git remote get-url origin 2>/dev/null || echo "")

if [ -z "$REMOTE" ]; then
    # 添加远程仓库
    git remote add origin https://gitee.com/woodsw0rd/2study.ai.git
    echo "✓ 已添加远程仓库: https://gitee.com/woodsw0rd/2study.ai.git"
else
    echo "当前远程仓库: $REMOTE"
    if [ "$REMOTE" != "https://gitee.com/woodsw0rd/2study.ai.git" ]; then
        git remote set-url origin https://gitee.com/woodsw0rd/2study.ai.git
        echo "✓ 已更新远程仓库"
    fi
fi

# 显示状态
git remote -v
git status

echo ""
echo "下一步操作:"
echo "  git add ."
echo "  git commit -m \"Initial commit\""
echo "  git push -u origin main"