import main
import requests
import user
import json

# Official Dracula color palette
dracula_colors = {
    "background": 0x282A36,
    "current_line": 0x44475A,
    "foreground": 0xF8F8F2,
    "comment": 0x6272A4,
    "purple": 0xBD93F9,
    "pink": 0xFF79C6,
    "cyan": 0x8BE9FD,
    "green": 0x50FA7B,
    "yellow": 0xF1FA8C,
    "orange": 0xFFB86C,
    "red": 0xFF5555,
}


def format_days(days: int) -> str:
    return f"{days:,} {'day' if days == 1 else 'days'}"


def topLogin(data: list) -> None:
    endpoint = main.webhook_discord_url

    rewards: user.Rewards = data[0]
    login: user.Login = data[1]
    bonus: user.Bonus | str = data[2]

    with open("login.json", "r", encoding="utf-8") as f:
        data22 = json.load(f)
        name1 = data22["cache"]["replaced"]["userGame"][0]["name"]
        fpids1 = data22["cache"]["replaced"]["userGame"][0]["friendCode"]

    messageBonus = ""
    nl = "\n"

    if bonus != "No Bonus":
        messageBonus += f"__{bonus.message}__{nl}```{nl.join(bonus.items)}```"
        if bonus.bonus_name:
            messageBonus += (
                f"{nl}__{bonus.bonus_name}__{nl}{bonus.bonus_detail}{nl}"
                f"```{nl.join(bonus.bonus_camp_items)}```"
            )
        messageBonus += "\n"

    jsonData = {
        "content": None,
        "embeds": [
            {
                "title": f"Fate/Grand Order Daily Login Manager - {main.fate_region}",
                "description": f"**Login success.**\n\n{messageBonus}".strip(),
                "color": dracula_colors["pink"],
                "fields": [
                    {
                        "name": "Master Profile",
                        "value": (
                            f"**Master:** {name1}\n"
                            f"**ID:** `{fpids1}`\n"
                            f"**Level:** {rewards.level}\n"
                            f"**AP:** {login.remaining_ap}"
                        ),
                        "inline": True,
                    },
                    {
                        "name": "Summon & Quartz",
                        "value": (
                            f"**Saint Quartz:** {rewards.stone:,}\n"
                            f"**Fragments:** {rewards.sqf01:,}\n"
                            f"**Summon Tickets:** {rewards.ticket:,}"
                        ),
                        "inline": True,
                    },
                    {
                        "name": "Login & Friend Points",
                        "value": (
                            f"**Streak:** {format_days(login.login_days)}\n"
                            f"**Total Logins:** {format_days(login.total_days)}\n"
                            f"**FP:** {login.total_fp:,} (`+{login.add_fp:,}`)"
                        ),
                        "inline": False,
                    },
                    {
                        "name": "Fruits & Saplings",
                        "value": (
                            f"**Golden:** {rewards.goldenfruit:,} | **Silver:** {rewards.silverfruit:,}\n"
                            f"**Bronze:** {rewards.bronzefruit:,} | **Blue Bronze:** {rewards.bluebronzefruit:,}\n"
                            f"**Bronze Sapling:** {rewards.bluebronzesapling:,}"
                        ),
                        "inline": True,
                    },
                    {
                        "name": "Materials & Grails",
                        "value": (
                            f"**Pure Prism:** {rewards.pureprism:,}\n"
                            f"**Holy Grail:** {rewards.holygrail:,}"
                        ),
                        "inline": True,
                    },
                ],
                "thumbnail": {
                    "url": "https://static.atlasacademy.io/JP/External/FGOPoker/314.png"
                },
            }
        ],
        "attachments": [],
    }

    headers = {"Content-Type": "application/json"}

    try:
        response = requests.post(endpoint, json=jsonData, headers=headers)
        response.raise_for_status()
        print("topLogin response:", response.status_code, response.text)
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)


def shop(item: str, quantity: str) -> None:
    # def shop(item: str, quantity: int) -> None:
    endpoint = main.webhook_discord_url

    jsonData = {
        "content": None,
        "embeds": [
            {
                "title": f"Fate/Grand Order Shop Manager - {main.fate_region}",
                "description": "",
                "color": dracula_colors["cyan"],
                "fields": [
                    {
                        "name": "Da Vinci's Workshop",
                        "value": f"Used {40 * quantity} AP on x{quantity} {item}",
                        "inline": False,
                    }
                ],
                "thumbnail": {
                    "url": "https://www.fate-go.jp/manga_fgo3/images/commnet_chara10.png"
                },
            }
        ],
        "attachments": [],
    }

    headers = {"Content-Type": "application/json"}

    try:
        response = requests.post(endpoint, json=jsonData, headers=headers)
        response.raise_for_status()
        print("shop response:", response.status_code, response.text)
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)


def drawFP(servants, missions) -> None:
    endpoint = main.webhook_discord_url

    message_mission = ""
    message_servant = ""

    if servants:
        servants_atlas = requests.get(
            "https://api.atlasacademy.io/export/NA/basic_svt.json"
        ).json()
        svt_dict = {svt["id"]: svt for svt in servants_atlas}

        for servant in servants:
            objectId = servant.objectId
            if objectId in svt_dict:
                svt = svt_dict[objectId]
                message_servant += f"`{svt['name']}` "

    if missions:
        for mission in missions:
            message_mission += (
                f"__{mission.message}__\n{mission.progressTo}/{mission.condition}\n"
            )

    jsonData = {
        "content": None,
        "embeds": [
            {
                "title": f"Fate/Grand Order FP Summon Manager - {main.fate_region}",
                "description": message_mission,
                "color": dracula_colors["green"],
                "fields": [
                    {
                        "name": "FP Gacha results",
                        "value": message_servant,
                        "inline": False,
                    }
                ],
                "thumbnail": {
                    "url": "https://www.fate-go.jp/manga_fgo3/images/commnet_chara04.png"
                },
            }
        ],
        "attachments": [],
    }

    headers = {"Content-Type": "application/json"}

    try:
        response = requests.post(endpoint, json=jsonData, headers=headers)
        response.raise_for_status()
        print("drawFP response:", response.status_code, response.text)
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)


def LTO_Gacha(servants) -> None:
    endpoint = main.webhook_discord_url

    message_servant = ""

    if servants:
        servants_atlas = requests.get(
            "https://api.atlasacademy.io/export/NA/basic_svt.json"
        ).json()
        svt_dict = {svt["id"]: svt for svt in servants_atlas}

        for servant in servants:
            objectId = servant.objectId
            if objectId in svt_dict:
                svt = svt_dict[objectId]
                message_servant += f"`{svt['name']}` "

    jsonData = {
        "content": None,
        "embeds": [
            {
                "title": f"FP Summoning - {main.fate_region}",
                "description": "FP Summoning Gacha",
                "color": dracula_colors["yellow"],
                "fields": [
                    {
                        "name": "Limited Cards",
                        "value": f"{message_servant}",
                        "inline": False,
                    }
                ],
                "thumbnail": {
                    "url": "https://www.fate-go.jp/manga_fgo/images/commnet_chara02_rv.png"
                },
            }
        ],
        "attachments": [],
    }

    headers = {"Content-Type": "application/json"}

    try:
        response = requests.post(endpoint, json=jsonData, headers=headers)
        response.raise_for_status()
        print("LTO_Gacha response:", response.status_code, response.text)
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)


def Present(name, namegift, object_id_count) -> None:
    # def Present(name: str, namegift: str, object_id_count: int) -> None:
    endpoint = main.webhook_discord_url

    jsonData = {
        "content": None,
        "embeds": [
            {
                "title": "Present Box",
                "description": "",
                "color": dracula_colors["purple"],
                "fields": [
                    {
                        "name": f"{name}",
                        "value": f"{namegift} x{object_id_count}",
                        "inline": False,
                    }
                ],
                "thumbnail": {
                    "url": "https://www.fate-go.jp/manga_fgo2/images/commnet_chara06.png"
                },
            }
        ],
        "attachments": [],
    }

    headers = {"Content-Type": "application/json"}

    try:
        response = requests.post(endpoint, json=jsonData, headers=headers)
        response.raise_for_status()
        print("Present response:", response.status_code, response.text)
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)
