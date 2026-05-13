### 描述

登录页面上，"Show password"复选框的位置与原始 PyPI 网站不同。在原始 PyPI 网站上，"Show password"复选框位于密码标签右侧同一行，而在 mock 中它位于密码输入框下方。

### 复现步骤

1. 打开登录页面 `/account/login/`
2. 查看"Password"字段区域的布局

### 期望行为

"Show password"复选框应与"Password (required)"标签在同一行，位于标签右侧。

### 实际行为

"Show password"复选框位于密码输入框下方的单独一行。
