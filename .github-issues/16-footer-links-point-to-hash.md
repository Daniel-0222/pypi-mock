### 描述

页脚中的多个链接指向 `#`（空锚点），点击后不会导航到任何实际页面。这包括 PyPI Blog、Logos & trademarks、Source code、Terms of Service、Report security issue、Privacy Notice、Acceptable Use Policy 等链接。

### 复现步骤

1. 滚动到页面底部的页脚区域
2. 点击任意一个链接（如"PyPI Blog"、"Terms of Service"、"Privacy Notice"等）

### 期望行为

每个页脚链接应指向对应的实际页面或外部资源，与原始 PyPI 网站一致。

### 实际行为

大部分页脚链接指向 `#`，点击后页面跳转到顶部，不会打开任何新页面或内容。
