import os
import uuid

import alibabacloud_oss_v2 as oss


REGION = "cn-beijing"
BUCKET = "education-test-private"
ENDPOINT = "https://oss-cn-beijing.aliyuncs.com"


def main():
    if not all(os.getenv(k) for k in (
        "OSS_ACCESS_KEY_ID",
        "OSS_ACCESS_KEY_SECRET",
    )):
        raise RuntimeError("请先配置 OSS 环境变量")

    # 初始化客户端
    config = oss.config.load_default()
    config.credentials_provider = (
        oss.credentials.EnvironmentVariableCredentialsProvider()
    )
    config.region = REGION
    config.endpoint = ENDPOINT

    client = oss.Client(config)

    # 使用随机文件名，避免覆盖已有文件
    key = f"langflow/mineru/test/{uuid.uuid4().hex}.txt"
    content = "你好，阿里云 OSS！Langflow MinerU 测试。".encode("utf-8")

    print(f"Bucket: {BUCKET}")
    print(f"Endpoint: {ENDPOINT}")
    print(f"Object Key: {key}")
    print("-" * 60)

    uploaded = False
    failed = False
    step = "上传"

    try:
        # 1. 上传
        result = client.put_object(
            oss.PutObjectRequest(
                bucket=BUCKET,
                key=key,
                body=content,
                content_type="text/plain; charset=utf-8",
            )
        )
        uploaded = True
        print(f"✅ 上传成功，HTTP {result.status_code}")

        # 2. 下载
        step = "下载"
        result = client.get_object(
            oss.GetObjectRequest(bucket=BUCKET, key=key)
        )

        with result.body as stream:
            downloaded = stream.read()

        print(f"✅ 下载成功，HTTP {result.status_code}")
        print(f"文件内容：{downloaded.decode('utf-8')}")

        # 3. 内容校验
        step = "内容校验"
        if downloaded != content:
            raise ValueError("上传与下载内容不一致")

        print("✅ 内容校验成功")

    except Exception as e:
        failed = True
        print(f"❌ {step}失败")
        print(f"{type(e).__name__}: {e}")

    finally:
        # 4. 仅删除本次上传的测试文件
        if uploaded:
            try:
                result = client.delete_object(
                    oss.DeleteObjectRequest(bucket=BUCKET, key=key)
                )
                print(f"✅ 删除成功，HTTP {result.status_code}")
            except Exception as e:
                failed = True
                print(f"❌ 删除失败：{e}")
                print(f"待清理文件：{key}")

    print("-" * 60)

    if failed:
        raise SystemExit("❌ OSS 测试未全部通过")

    print("✅ OSS 测试全部通过")


if __name__ == "__main__":
    main()
