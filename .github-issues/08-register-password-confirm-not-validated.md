### 描述

注册页面缺少密码确认验证。虽然表单中有"Confirm password"字段，但提交表单时后端并没有检查两个密码字段是否匹配。

### 复现步骤

1. 打开注册页面 `/account/register/`
2. 填写所有字段，但在"Password"和"Confirm password"中输入不同的密码
3. 点击"Create account"提交表单

### 期望行为

当两次输入的密码不一致时，应显示错误提示（如"Passwords do not match"），并阻止账户创建。

### 实际行为

即使两次密码不一致，账户也会被成功创建，"Confirm password"字段实际上没有被验证。
