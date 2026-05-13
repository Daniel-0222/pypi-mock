### 描述

包详情页面的侧边栏缺少"Unverified details"区块。在原始 PyPI 网站上，侧边栏分为"Verified details"和"Unverified details"两个区块，分别列出经过 PyPI 验证和未验证的项目信息。

### 复现步骤

1. 打开任意包详情页面（如 `/project/Flask/`）
2. 查看左侧侧边栏中的详情区块

### 期望行为

侧边栏应包含两个独立的区块：
- "Verified details"：显示已验证的项目链接和信息
- "Unverified details"：显示未验证的项目链接（如 Changes、Chat、Documentation、Donate 等）

### 实际行为

侧边栏只有一个"Verified details"区块，缺少"Unverified details"区块及其中的额外项目链接。
