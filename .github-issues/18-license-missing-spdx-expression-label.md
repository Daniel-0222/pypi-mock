### 描述

在原始 PyPI 网站的包详情页面，侧边栏中"Meta"区域显示的是"License Expression: BSD-3-Clause"并有一个"SPDX License Expression"的注释链接。而 mock 中只显示"License: BSD-3-Clause"，缺少 SPDX 标注。

### 复现步骤

1. 打开任意包详情页面（如 `/project/Flask/`）
2. 查看左侧侧边栏中"Meta"区域的许可证信息

### 期望行为

许可证字段应显示为"License Expression: BSD-3-Clause"，并附有"SPDX License Expression"注释，与原始 PyPI 网站一致。

### 实际行为

许可证字段显示为"License: BSD-3-Clause"，缺少"Expression"和"SPDX"相关标注。
