### 描述

包详情页面的导航选项卡（Project description、Release history、Download files）在原始 PyPI 网站上是通过 URL 变化实现的（点击后页面会完整加载对应内容），而在 mock 中使用的是 JavaScript 隐藏/显示 div 的方式。这导致用户无法通过浏览器的后退按钮回到之前查看的选项卡，也无法直接分享包含特定选项卡状态的 URL。

### 复现步骤

1. 打开包详情页面（如 `/project/Flask/`）
2. 点击"Release history"选项卡
3. 尝试使用浏览器的后退按钮

### 期望行为

点击不同选项卡时，URL 应发生变化（如通过 hash 或路径区分），用户可以通过后退按钮回到之前的选项卡视图，也可以分享指向特定选项卡的链接。

### 实际行为

点击选项卡只是通过 JavaScript 切换 div 的显示状态，URL 不会改变，浏览器后退按钮会离开当前页面而非切换选项卡。
