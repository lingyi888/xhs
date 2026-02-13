@echo off
chcp 65001 >nul
echo 🔍 正在反编译 sm_v3.pyc...
:: 固定反编译 sm_v3.pyc，生成 sm_v3.py
uncompyle6 sm_v3.pyc > sm_v3.py

if exist sm_v3.py (
    echo ✅ 反编译成功！生成的Python源码文件是：sm_v3.py
    echo 📌 请直接打开 sm_v3.py 查看核心逻辑！
) else (
    echo ❌ 反编译失败！请检查：
    echo 1. 是否装了Python 3.10并添加到PATH
    echo 2. sm_v3.pyc 是否已修复文件头
)
pause