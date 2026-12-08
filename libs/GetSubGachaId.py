import json
import main
import requests

from mytime import GetTimeStamp


def GetGachaSubIdFP(region):
    try:
        response = requests.get(
            f"https://api.atlasacademy.io/repo/NA/master/mstGachaSub.json", timeout=15
        )
        response.raise_for_status()
        gachaList = response.json()
    except Exception as e:
        # If the host ever fails, return None so drawFP() falls back to subId 0 (default FP pool), like JP does.
        main.logger.info(f"Failed to fetch FP gacha list, using default pool: {e}")
        return None

    timeNow = GetTimeStamp()
    priority = 0
    goodGacha = {}

    for gacha in gachaList:
        if gacha.get("gachaId") != 1:
            continue  # FP summon only; ignore every other gacha's sub
        openedAt = gacha["openedAt"]
        closedAt = gacha["closedAt"]

        # 修正逻辑运算符
        if openedAt <= timeNow and timeNow <= closedAt:
            p = int(gacha["priority"])
            if p > priority:
                priority = p
                goodGacha = gacha

    # 检查是否找到了合适的 gacha
    if not goodGacha:
        main.logger.info("No suitable gacha found")
        return None

    # 确认 'id' 键是否存在
    if "id" not in goodGacha:
        main.logger.info("Key 'id' not found in the selected gacha")
        return None

    return str(goodGacha["id"])
