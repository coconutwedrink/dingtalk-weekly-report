import os
import requests
import json
from datetime import datetime

class DingTalkUploader:
    def __init__(self):
        # 钉钉开放平台配置
        self.app_key = ""  # 需要从钉钉开发者后台获取
        self.app_secret = ""  # 需要从钉钉开发者后台获取
        self.access_token = None
        self.token_expires_at = None
        
        # 钉钉文档 API
        self.base_url = "https://api.dingtalk.com"
    
    def get_access_token(self):
        """获取钉钉访问令牌"""
        if self.access_token and self.token_expires_at and datetime.now() < self.token_expires_at:
            return self.access_token
        
        url = f"{self.base_url}/v1.0/oauth2/accessToken"
        params = {
            "appKey": self.app_key,
            "appSecret": self.app_secret
        }
        
        try:
            response = requests.get(url, params=params)
            result = response.json()
            
            if result.get("code") == 0:
                self.access_token = result["data"]["accessToken"]
                # 令牌有效期通常为 7200 秒
                self.token_expires_at = datetime.now()
                print(f"成功获取钉钉访问令牌")
                return self.access_token
            else:
                print(f"获取访问令牌失败：{result}")
                return None
        except Exception as e:
            print(f"获取访问令牌异常：{e}")
            return None
    
    def upload_file(self, file_path, agent_id):
        """上传文件到钉钉"""
        access_token = self.get_access_token()
        if not access_token:
            return None
        
        url = f"{self.base_url}/v1.0/robot/files/upload"
        headers = {
            "x-acs-dingtalk-access-token": access_token
        }
        
        try:
            with open(file_path, 'rb') as f:
                files = {
                    'file': f
                }
                data = {
                    'agentId': agent_id
                }
                response = requests.post(url, headers=headers, files=files, data=data)
                result = response.json()
                
                if result.get("code") == 0:
                    file_id = result["data"]["fileId"]
                    print(f"文件上传成功，fileId: {file_id}")
                    return file_id
                else:
                    print(f"文件上传失败：{result}")
                    return None
        except Exception as e:
            print(f"文件上传异常：{e}")
            return None
    
    def send_file_to_chat(self, file_id, chat_id):
        """发送文件到钉钉聊天"""
        access_token = self.get_access_token()
        if not access_token:
            return False
        
        url = f"{self.base_url}/v1.0/robot/oToMessages/send"
        headers = {
            "x-acs-dingtalk-access-token": access_token,
            "Content-Type": "application/json"
        }
        
        payload = {
            "chatId": chat_id,
            "msgKey": "sampleFile",
            "msgParam": json.dumps({
                "fileId": file_id
            })
        }
        
        try:
            response = requests.post(url, headers=headers, json=payload)
            result = response.json()
            
            if result.get("code") == 0:
                print(f"文件发送成功")
                return True
            else:
                print(f"文件发送失败：{result}")
                return False
        except Exception as e:
            print(f"文件发送异常：{e}")
            return False
    
    def update_dingtalk_doc(self, doc_id, file_path):
        """更新钉钉文档（需要钉钉文档 API 权限）"""
        access_token = self.get_access_token()
        if not access_token:
            return False
        
        # 钉钉文档更新 API（需要使用钉钉文档开放 API）
        # 注意：这需要根据实际的钉钉文档 API 进行调整
        url = f"{self.base_url}/v1.0/doc/files/{doc_id}/content"
        headers = {
            "x-acs-dingtalk-access-token": access_token,
            "Content-Type": "application/json"
        }
        
        try:
            # 读取 Excel 文件内容
            with open(file_path, 'rb') as f:
                file_content = f.read()
            
            # 转换为 base64 编码（根据 API 要求）
            import base64
            content_base64 = base64.b64encode(file_content).decode('utf-8')
            
            payload = {
                "content": content_base64,
                "contentType": "xlsx"
            }
            
            response = requests.put(url, headers=headers, json=payload)
            result = response.json()
            
            if result.get("code") == 0:
                print(f"文档更新成功")
                return True
            else:
                print(f"文档更新失败：{result}")
                return False
        except Exception as e:
            print(f"文档更新异常：{e}")
            return False


def upload_to_dingtalk(file_path, agent_id=None, chat_id=None, doc_id=None):
    """
    上传 Excel 文件到钉钉并共享
    
    参数:
        file_path: Excel 文件路径
        agent_id: 钉钉应用 ID
        chat_id: 钉钉群聊 ID
        doc_id: 钉钉文档 ID（用于更新现有文档）
    """
    uploader = DingTalkUploader()
    
    # 从环境变量或配置文件读取配置
    uploader.app_key = os.getenv("DINGTALK_APP_KEY", "")
    uploader.app_secret = os.getenv("DINGTALK_APP_SECRET", "")
    
    if not uploader.app_key or not uploader.app_secret:
        print("错误：请配置钉钉 app_key 和 app_secret")
        print("可以通过以下方式配置：")
        print("1. 设置环境变量：DINGTALK_APP_KEY 和 DINGTALK_APP_SECRET")
        print("2. 或者在代码中直接设置")
        return False
    
    # 如果是更新现有文档
    if doc_id:
        print(f"更新钉钉文档：{doc_id}")
        return uploader.update_dingtalk_doc(doc_id, file_path)
    
    # 如果是发送文件到群聊
    if agent_id and chat_id:
        print(f"上传文件并发送到群聊：{chat_id}")
        file_id = uploader.upload_file(file_path, agent_id)
        if file_id:
            return uploader.send_file_to_chat(file_id, chat_id)
        return False
    
    print("请指定要执行的操作：更新文档 (doc_id) 或发送文件到群聊 (agent_id 和 chat_id)")
    return False


if __name__ == "__main__":
    # 示例用法
    excel_file = "weekly_reports_summary.xlsx"
    
    if os.path.exists(excel_file):
        # 方式 1: 更新现有钉钉文档
        # doc_id = "your_doc_id"
        # upload_to_dingtalk(excel_file, doc_id=doc_id)
        
        # 方式 2: 发送文件到钉钉群聊
        # agent_id = "your_agent_id"
        # chat_id = "your_chat_id"
        # upload_to_dingtalk(excel_file, agent_id=agent_id, chat_id=chat_id)
        
        print("请配置钉钉凭证并选择操作方式")
    else:
        print(f"Excel 文件不存在：{excel_file}")
