### 描述

包详情页面的"Download files"选项卡缺少文件哈希信息和文件详情展开功能。在原始 PyPI 网站上，每个下载文件都有"view details"链接，点击后可以查看文件的 SHA256、MD5、BLAKE2 哈希值以及上传方式等详细信息。

### 复现步骤

1. 打开任意包详情页面（如 `/project/Flask/`）
2. 点击左侧导航中的"Download files"
3. 查看文件列表中的信息

### 期望行为

每个文件条目应包含：
- "view details"链接或可展开区域
- 点击后显示文件的 SHA256、MD5、BLAKE2b-256 哈希值
- 上传方式信息（如"Uploaded using Trusted Publishing"）

### 实际行为

文件列表只显示文件名、大小和上传日期，没有哈希值或详情展开功能。文件名链接指向 `#`，无法实际下载。
