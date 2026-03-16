# 服务器环境部署指南

本指南说明如何在固定服务器上部署和运行论文总结批处理软件，解决IP白名单问题。

## 服务器环境优势

- ✅ **固定IP**：服务器IP固定，只需添加一次白名单
- ✅ **稳定运行**：24/7全天候运行
- ✅ **批量处理**：支持大量论文的批量处理
- ✅ **定时任务**：可设置定时自动处理
- ✅ **远程管理**：通过SSH远程管理

## 系统要求

### 硬件要求
- CPU: 2核以上
- 内存: 4GB以上
- 存储空间: 50GB以上
- 网络: 稳定的网络连接

### 软件要求
- Python 3.8+
- Git
- 稳定的网络环境

## 部署步骤

### 步骤1：服务器准备

1. **选择服务器**：可以使用阿里云、腾讯云、AWS等云服务器
2. **获取固定IP**：确保服务器有固定的公网IP
3. **安装系统**：推荐使用 Ubuntu 20.04 LTS 或 CentOS 8+

### 步骤2：环境配置

1. **安装依赖**：
   ```bash
   # Ubuntu/Debian
   apt update && apt install -y python3 python3-pip git
   
   # CentOS/RHEL
   yum install -y python3 python3-pip git
   ```

2. **克隆代码**：
   ```bash
   git clone https://your-repo-url/paper-summarizer.git
   cd paper-summarizer
   ```

3. **安装Python依赖**：
   ```bash
   pip3 install -r requirements.txt
   ```

### 步骤3：配置文件

1. **复制配置文件**：
   ```bash
   cp .env.example .env
   ```

2. **编辑 .env 文件**：
   ```bash
   nano .env
   ```

   配置内容：
   ```env
   # 阿里云百练API配置
   OPENAI_API_KEY=你的API密钥
   OPENAI_MODEL=qwen-turbo
   OPENAI_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1

   # 微信公众号配置
   WECHAT_APPID=你的AppID
   WECHAT_SECRET=你的AppSecret

   # 服务器模式配置
   SERVER_MODE=True
   SERVER_IP=你的服务器公网IP

   # 输出配置
   OUTPUT_FORMAT=markdown
   OUTPUT_ENCODING=utf-8

   # 处理配置
   MAX_RETRIES=3
   TIMEOUT=300
   ```

### 步骤4：微信公众号IP白名单配置

1. **登录微信公众平台**：
   - https://mp.weixin.qq.com/

2. **添加IP白名单**：
   - 进入「设置与开发」→「基本配置」
   - 找到「IP白名单」
   - 添加你的服务器公网IP
   - 点击「确认保存」

### 步骤5：测试运行

1. **测试论文处理**：
   ```bash
   # 创建测试目录
   mkdir -p test_papers
   # 放入测试PDF文件
   # 运行处理
   python3 main.py -i test_papers -o test_output
   ```

2. **测试微信发布**：
   ```bash
   python3 publish_to_wechat.py -f test_output/xxx_summary_xxx.md --publish
   ```

## 服务器运行模式

### 模式1：手动运行

```bash
# 处理论文
python3 main.py -i papers -o output

# 发布到微信
python3 publish_to_wechat.py -f output/*.md --publish
```

### 模式2：定时任务

1. **创建定时任务脚本**：
   ```bash
   nano run_paper_summary.sh
   ```

   脚本内容：
   ```bash
   #!/bin/bash
   cd /path/to/paper-summarizer
   python3 main.py -i papers -o output
   for file in output/*.md; do
       python3 publish_to_wechat.py -f "$file" --publish
   done
   ```

2. **设置执行权限**：
   ```bash
   chmod +x run_paper_summary.sh
   ```

3. **添加crontab定时任务**：
   ```bash
   crontab -e
   ```

   添加：
   ```
   # 每天凌晨2点运行
   0 2 * * * /path/to/paper-summarizer/run_paper_summary.sh >> /path/to/paper-summarizer/cron.log 2>&1
   ```

### 模式3：批量处理

1. **创建批量处理脚本**：
   ```bash
   nano batch_process.py
   ```

   脚本内容：
   ```python
   import os
   import subprocess
   from pathlib import Path

   # 配置
   input_dir = Path('./papers')
   output_dir = Path('./output')
   output_dir.mkdir(exist_ok=True)

   # 处理所有论文
   print("开始批量处理论文...")
   subprocess.run(['python3', 'main.py', '-i', str(input_dir), '-o', str(output_dir)])

   # 发布所有总结
   print("开始发布到微信公众号...")
   for md_file in output_dir.glob('*.md'):
       print(f"发布: {md_file.name}")
       subprocess.run(['python3', 'publish_to_wechat.py', '-f', str(md_file), '--publish'])

   print("批量处理完成！")
   ```

2. **运行批量处理**：
   ```bash
   python3 batch_process.py
   ```

## 监控和维护

### 日志管理

- **应用日志**：`logs/` 目录
- **定时任务日志**：`cron.log`
- **系统日志**：`/var/log/syslog`

### 常见问题

#### Q: 服务器IP变化了怎么办？

A: 更新 `.env` 文件中的 `SERVER_IP`，并在微信公众号后台更新IP白名单。

#### Q: 处理过程中出现错误怎么办？

A: 查看日志文件，根据错误信息进行排查。常见问题：
- API密钥错误
- IP白名单未添加
- 网络连接问题
- 论文文件格式问题

#### Q: 如何提高处理速度？

A: 
- 增加服务器配置
- 优化批量处理脚本
- 合理设置并发数

#### Q: 如何自动备份数据？

A: 
```bash
# 创建备份脚本
nano backup.sh

# 内容
#!/bin/bash
BACKUP_DIR="/path/to/backup"
mkdir -p $BACKUP_DIR
tar -czf $BACKUP_DIR/paper-summarizer-$(date +%Y%m%d).tar.gz /path/to/paper-summarizer/output

# 设置定时备份
crontab -e
# 添加：0 3 * * * /path/to/backup.sh
```

## 安全建议

1. **API密钥保护**：
   - 不要将 `.env` 文件提交到版本控制
   - 设置文件权限为 600

2. **服务器安全**：
   - 开启防火墙
   - 禁用root登录
   - 使用SSH密钥登录
   - 定期更新系统

3. **数据安全**：
   - 定期备份重要数据
   - 加密存储敏感信息
   - 限制文件访问权限

## 性能优化

1. **内存优化**：
   - 处理大论文时增加内存
   - 使用 swap 空间

2. **网络优化**：
   - 选择网络质量好的服务器
   - 使用CDN加速

3. **处理优化**：
   - 分批处理大量论文
   - 使用多线程处理

## 部署架构

### 单机部署

```
┌─────────────────────────┐
│       服务器            │
├─────────────────────────┤
│  ┌───────────────────┐  │
│  │ 论文处理模块      │  │
│  ├───────────────────┤  │
│  │ 微信发布模块      │  │
│  ├───────────────────┤  │
│  │ 定时任务          │  │
│  └───────────────────┘  │
└─────────────────────────┘
        │
        ▼
┌─────────────────────────┐
│     微信公众号平台      │
└─────────────────────────┘
```

### 扩展部署

```
┌─────────────────────────┐     ┌─────────────────────────┐
│    前端服务器          │     │    处理服务器          │
├─────────────────────────┤     ├─────────────────────────┤
│  ┌───────────────────┐  │     │  ┌───────────────────┐  │
│  │  Web界面          │  │     │  │ 论文处理集群      │  │
│  └───────────────────┘  │     │  ├───────────────────┤  │
└─────────────────────────┘     │  │ 发布模块          │  │
        │                      │  └───────────────────┘  │
        ▼                      └─────────────────────────┘
┌─────────────────────────┐               │
│     数据库服务器        │               │
└─────────────────────────┘               │
        │                                │
        └────────────────┬───────────────┘
                         ▼
                ┌─────────────────────────┐
                │     微信公众号平台      │
                └─────────────────────────┘
```

## 故障排查

### 常见错误及解决方案

| 错误信息 | 可能原因 | 解决方案 |
|---------|---------|--------|
| `invalid ip` | IP白名单未添加 | 在微信后台添加服务器IP |
| `invalid media_id` | 内容格式错误 | 检查文章格式，确保符合微信规范 |
| `access_token invalid` | token过期 | 代码会自动重试，无需手动处理 |
| `网络错误` | 网络连接问题 | 检查服务器网络连接 |
| `API密钥错误` | API密钥无效 | 检查API密钥配置 |

### 监控命令

```bash
# 查看进程
ps aux | grep python

# 查看日志
tail -f logs/paper_summarizer_*.log

# 查看网络连接
netstat -tuln

# 查看系统负载
top
```

## 总结

在固定服务器上部署论文总结批处理软件可以有效解决IP白名单问题，实现稳定、自动化的论文处理和发布流程。通过合理的配置和监控，可以构建一个高效、可靠的学术论文处理系统。

---

**注意**：本指南适用于Linux服务器环境，Windows服务器请参考相应的配置方法。
