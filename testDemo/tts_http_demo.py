#coding=utf-8

'''
requires Python 3.6 or later
pip install requests
'''
import base64
import json
import uuid
import time

import requests

# 填写平台申请的appid, access_token以及cluster
appid = "3333183568"
access_token= "-ZCcGv-nG1AsmhLzBOcRY_Yblwza-drv"
cluster = "volcano_tts"

voice_type = "zh_female_meilinvyou_moon_bigtts"
host = "openspeech.bytedance.com"
api_url = f"https://{host}/api/v1/tts"

header = {"Authorization": f"Bearer;{access_token}"}

request_json = {
    "app": {
        "appid": appid,
        "token": "access_token",
        "cluster": cluster
    },
    "user": {
        "uid": "388808087185088"
    },
    "audio": {
        "voice_type": voice_type,
        "encoding": "wav",
        "speed_ratio": 1.0,
        "volume_ratio": 1.0,
        "pitch_ratio": 1.0,
    },
    "request": {
        "reqid": str(uuid.uuid4()),
        "text": "蔡虚坤蔡虚坤蔡虚坤蔡虚蔡虚坤坤蔡虚坤蔡虚坤22,蔡虚坤蔡虚坤蔡虚坤蔡虚坤蔡虚坤蔡虚坤蔡虚坤2蔡虚2,蔡虚坤蔡虚坤蔡虚坤蔡虚坤蔡虚坤蔡虚坤22",
        "text_type": "plain",
        "operation": "query",
        "with_frontend": 1,
        "frontend_type": "unitTson"

    }
}

if __name__ == '__main__':
    try:
        # 开始时间戳
        start_ts = time.time()
        print(f"SDK测试开始时间戳：{start_ts}")
        resp = requests.post(api_url, json.dumps(request_json), headers=header)
        print(f"resp body: \n{resp.json()}")
        if "data" in resp.json():
            data = resp.json()["data"]
            file_to_save = open("test_submit.wav", "wb")
            file_to_save.write(base64.b64decode(data))
            # 结束时间戳 + 耗时计算
        end_ts = time.time()
        print(f"SDK测试结束时间戳：{end_ts}")
        print(f"总耗时：{end_ts - start_ts:.3f} 秒（{(end_ts - start_ts) * 1000 :.0f} 毫秒）")
    except Exception as e:
        e.with_traceback()
