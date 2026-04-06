BASE_URL = "https://openapi-t.tdcc.com.tw"

API_VERSION = "v1"

from auth.none import get_auth_headers

# All TDCC OpenData endpoints — GET only, no parameters required.
# Grouped by category for readability.
ENDPOINTS = {
    # === 1. 股務資訊 (Share Administration) ===
    "1-1": f"/{API_VERSION}/opendata/1-1",      # 證券基本資料
    "1-2": f"/{API_VERSION}/opendata/1-2",      # 公司股務單位資料
    "1-3": f"/{API_VERSION}/opendata/1-3",      # 固定收益證券發行資料
    "1-4": f"/{API_VERSION}/opendata/1-4",      # 發行人董監分戶保管
    "1-5": f"/{API_VERSION}/opendata/1-5",      # 集保戶股權分散表
    "1-6": f"/{API_VERSION}/opendata/1-6",      # 債券持有對象分析
    "1-7": f"/{API_VERSION}/opendata/1-7",      # 有價證券帳簿劃撥配發交付日期
    "1-8-1": f"/{API_VERSION}/opendata/1-8-1",  # 債券基本資料
    "1-8-2": f"/{API_VERSION}/opendata/1-8-2",  # 債券還本付息明細資料
    "1-9": f"/{API_VERSION}/opendata/1-9",      # 私募：普通股
    "1-10": f"/{API_VERSION}/opendata/1-10",    # 私募：特別股
    "1-11": f"/{API_VERSION}/opendata/1-11",    # 私募：公司債
    "1-12": f"/{API_VERSION}/opendata/1-12",    # 私募：轉換公司債
    "1-13": f"/{API_VERSION}/opendata/1-13",    # 轉換/認股價格變更
    "1-14": f"/{API_VERSION}/opendata/1-14",    # 董事收購相關資訊

    # === 2. 權益/固定收益/票券統計 ===
    "2-1": f"/{API_VERSION}/opendata/2-1",      # 保管業務概況表
    "2-2": f"/{API_VERSION}/opendata/2-2",      # 債券收付統計表
    "2-10": f"/{API_VERSION}/opendata/2-10",    # 票券保管結算交割統計表
    "2-11": f"/{API_VERSION}/opendata/2-11",    # 次級市場ABCP
    "2-12": f"/{API_VERSION}/opendata/2-12",    # ABCP成交資訊
    "2-13": f"/{API_VERSION}/opendata/2-13",    # 國庫券成交資訊
    "2-14": f"/{API_VERSION}/opendata/2-14",    # 國庫券買賣斷成交行情
    "2-15": f"/{API_VERSION}/opendata/2-15",    # TAIBIR當日初級發行利率報價
    "2-16": f"/{API_VERSION}/opendata/2-16",    # TAIBIR當日次級買賣利率報價
    "2-17": f"/{API_VERSION}/opendata/2-17",    # TAIBIR 01當日定盤利率
    "2-18": f"/{API_VERSION}/opendata/2-18",    # TAIBIR 02當日定盤利率
    "2-19": f"/{API_VERSION}/opendata/2-19",    # TAIBIR 01歷史定盤利率
    "2-20": f"/{API_VERSION}/opendata/2-20",    # TAIBIR 02歷史定盤利率
    "2-21": f"/{API_VERSION}/opendata/2-21",    # TAIBIR 02上線前歷史
    "2-22": f"/{API_VERSION}/opendata/2-22",    # 上市證券月分析表
    "2-23": f"/{API_VERSION}/opendata/2-23",    # 上櫃證券月分析表
    "2-24": f"/{API_VERSION}/opendata/2-24",    # 興櫃證券月分析表
    "2-25": f"/{API_VERSION}/opendata/2-25",    # 上市保管週餘額表
    "2-26": f"/{API_VERSION}/opendata/2-26",    # 上櫃保管週餘額表
    "2-27": f"/{API_VERSION}/opendata/2-27",    # 上櫃保管週餘額表(二)
    "2-28": f"/{API_VERSION}/opendata/2-28",    # 上市櫃合併週餘額表
    "2-29": f"/{API_VERSION}/opendata/2-29",    # 上市櫃合併週餘額表(二)
    "2-30": f"/{API_VERSION}/opendata/2-30",    # 短期票券流通餘額表
    "2-31": f"/{API_VERSION}/opendata/2-31",    # 結算交割時間統計
    "2-32": f"/{API_VERSION}/opendata/2-32",    # 參加單位一覽表
    "2-33": f"/{API_VERSION}/opendata/2-33",    # 票券部位別統計月報
    "2-34": f"/{API_VERSION}/opendata/2-34",    # 債券存摺開立統計月報
    "2-35": f"/{API_VERSION}/opendata/2-35",    # 債券存摺開立統計年報
    "2-36": f"/{API_VERSION}/opendata/2-36",    # 票券撥轉月報表
    "2-37": f"/{API_VERSION}/opendata/2-37",    # 次級交易清算交割統計月報
    "2-38": f"/{API_VERSION}/opendata/2-38",    # 次級交易清算交割統計月報(二)
    "2-39": f"/{API_VERSION}/opendata/2-39",    # 境外結構型商品月累計統計
    "2-41": f"/{API_VERSION}/opendata/2-41",    # ETF月分析表
    "2-42": f"/{API_VERSION}/opendata/2-42",    # 開放式受益憑證月分析表
    "2-43": f"/{API_VERSION}/opendata/2-43",    # 黃金現貨月分析表
    "2-44": f"/{API_VERSION}/opendata/2-44",    # TDR月分析表

    # === 3. 境外基金資訊 ===
    "3-1": f"/{API_VERSION}/opendata/3-1",      # 總代理資訊
    "3-2": f"/{API_VERSION}/opendata/3-2",      # 基金基本資料
    "3-3": f"/{API_VERSION}/opendata/3-3",      # 機構基本資料
    "3-4": f"/{API_VERSION}/opendata/3-4",      # 基金淨值
    "3-5": f"/{API_VERSION}/opendata/3-5",      # 配息資訊
    "3-6": f"/{API_VERSION}/opendata/3-6",      # 報價日/營業日
    "3-7": f"/{API_VERSION}/opendata/3-7",      # 銷售機構查詢
    "3-8": f"/{API_VERSION}/opendata/3-8",      # 市場資訊-彙總
    "3-9": f"/{API_VERSION}/opendata/3-9",      # 市場資訊-計價幣別
    "3-10": f"/{API_VERSION}/opendata/3-10",    # 市場資訊-基金類別
    "3-11": f"/{API_VERSION}/opendata/3-11",    # 市場資訊-投資區域別
    "3-12": f"/{API_VERSION}/opendata/3-12",    # 平台使用機構
    "3-13": f"/{API_VERSION}/opendata/3-13",    # 款項收付銀行
    "3-14": f"/{API_VERSION}/opendata/3-14",    # 全國性繳費稅金融機構
    "3-15": f"/{API_VERSION}/opendata/3-15",    # 短線交易/反稀釋
    "3-16": f"/{API_VERSION}/opendata/3-16",    # 總覽-美元計價
    "3-17": f"/{API_VERSION}/opendata/3-17",    # 總覽-歐元計價
    "3-18": f"/{API_VERSION}/opendata/3-18",    # 總覽-日圓計價
    "3-19": f"/{API_VERSION}/opendata/3-19",    # 總覽-其他幣別
    "3-20": f"/{API_VERSION}/opendata/3-20",    # 總覽-全球型
    "3-21": f"/{API_VERSION}/opendata/3-21",    # 總覽-單一國家型
    "3-22": f"/{API_VERSION}/opendata/3-22",    # 總覽-區域型
    "3-23": f"/{API_VERSION}/opendata/3-23",    # 公平價格調整機制
    "3-25": f"/{API_VERSION}/opendata/3-25",    # 總覽-股票型
    "3-26": f"/{API_VERSION}/opendata/3-26",    # 總覽-固定收益型
    "3-27": f"/{API_VERSION}/opendata/3-27",    # 總覽-平衡型
    "3-28": f"/{API_VERSION}/opendata/3-28",    # 總覽-貨幣市場型
    "3-29": f"/{API_VERSION}/opendata/3-29",    # 總覽-ETF
    "3-30": f"/{API_VERSION}/opendata/3-30",    # 總覽-其他類型
    "3-31": f"/{API_VERSION}/opendata/3-31",    # 反稀釋機制

    # === 4. 境外結構型商品 ===
    "4-1": f"/{API_VERSION}/opendata/4-1",      # 發行人/總代理人資訊
    "4-2": f"/{API_VERSION}/opendata/4-2",      # 商品總覽
    "4-3": f"/{API_VERSION}/opendata/4-3",      # 機構基本資料
    "4-4": f"/{API_VERSION}/opendata/4-4",      # 受託或銷售機構
    "4-5": f"/{API_VERSION}/opendata/4-5",      # 參考價格
    "4-6": f"/{API_VERSION}/opendata/4-6",      # 配息資訊
    "4-7": f"/{API_VERSION}/opendata/4-7",      # 公告訊息
    "4-8": f"/{API_VERSION}/opendata/4-8",      # 商品總覽(已到期)
    "4-9": f"/{API_VERSION}/opendata/4-9",      # 參考價格(已到期)
    "4-10": f"/{API_VERSION}/opendata/4-10",    # 配息資訊(已到期)
    "4-11": f"/{API_VERSION}/opendata/4-11",    # 統計-股權
    "4-12": f"/{API_VERSION}/opendata/4-12",    # 統計-利率
    "4-13": f"/{API_VERSION}/opendata/4-13",    # 統計-匯率
    "4-14": f"/{API_VERSION}/opendata/4-14",    # 統計-指數
    "4-15": f"/{API_VERSION}/opendata/4-15",    # 統計-商品
    "4-16": f"/{API_VERSION}/opendata/4-16",    # 統計-信用事件
    "4-17": f"/{API_VERSION}/opendata/4-17",    # 統計-其他利益
    "4-18": f"/{API_VERSION}/opendata/4-18",    # 統計-澳幣
    "4-19": f"/{API_VERSION}/opendata/4-19",    # 統計-加幣
    "4-20": f"/{API_VERSION}/opendata/4-20",    # 統計-人民幣
    "4-21": f"/{API_VERSION}/opendata/4-21",    # 統計-歐元
    "4-22": f"/{API_VERSION}/opendata/4-22",    # 統計-英鎊
    "4-23": f"/{API_VERSION}/opendata/4-23",    # 統計-港幣
    "4-24": f"/{API_VERSION}/opendata/4-24",    # 統計-日圓
    "4-25": f"/{API_VERSION}/opendata/4-25",    # 統計-紐西蘭幣
    "4-26": f"/{API_VERSION}/opendata/4-26",    # 統計-美元
    "4-27": f"/{API_VERSION}/opendata/4-27",    # 統計-南非幣
    "4-28": f"/{API_VERSION}/opendata/4-28",    # 統計-瑞士法郎
    "4-29": f"/{API_VERSION}/opendata/4-29",    # 統計-瑞典克朗

    # === 5. 期信基金資訊 ===
    "5-1": f"/{API_VERSION}/opendata/5-1",      # 基金總覽
    "5-2": f"/{API_VERSION}/opendata/5-2",      # 基金基本資料
    "5-3": f"/{API_VERSION}/opendata/5-3",      # 銷售機構資訊
    "5-4": f"/{API_VERSION}/opendata/5-4",      # 基金淨值
    "5-5": f"/{API_VERSION}/opendata/5-5",      # 投資概況
    "5-6": f"/{API_VERSION}/opendata/5-6",      # 期信事業資訊
    "5-7": f"/{API_VERSION}/opendata/5-7",      # 公告訊息
    "5-8": f"/{API_VERSION}/opendata/5-8",      # 期貨信託契約
    "5-9": f"/{API_VERSION}/opendata/5-9",      # 非營業日查詢
    "5-10": f"/{API_VERSION}/opendata/5-10",    # 機構資訊統計
    "5-11": f"/{API_VERSION}/opendata/5-11",    # 募集統計
    "5-12": f"/{API_VERSION}/opendata/5-12",    # 銷售統計
    "5-13": f"/{API_VERSION}/opendata/5-13",    # 投資概況-投資標的
    "5-16": f"/{API_VERSION}/opendata/5-16",    # 特定人募集統計

    # === 6. 股東e票通 ===
    "6-1": f"/{API_VERSION}/opendata/6-1",      # 股東常會電子投票
    "6-2": f"/{API_VERSION}/opendata/6-2",      # 股東臨時會電子投票
    "6-3": f"/{API_VERSION}/opendata/6-3",      # 電子投票比率統計
}


def get_headers() -> dict:
    """Get request headers."""
    headers = {
        "Accept": "application/json",
    }
    headers.update(get_auth_headers())
    return headers


def get_url(endpoint_key: str, **kwargs) -> str:
    """Build full URL for an endpoint."""
    path = ENDPOINTS[endpoint_key]
    if kwargs:
        path = path.format(**kwargs)
    return f"{BASE_URL}{path}"
