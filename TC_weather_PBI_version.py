from datetime import date
import meteostat as ms

# 指定地點與時間範圍
POINT = ms.Point(24.161750241069935, 120.67625389154102) # 台中
START = date(2025, 1, 1)
END = date(2025, 12, 31)

# 找附近的氣象站
stations = ms.stations.nearby(POINT, limit=4)

# 取得每日資料並插值
ts = ms.daily(stations, START, END)
df = ms.interpolate(ts, POINT).fetch()

# 把 index (日期) 轉成一個欄位，方便 Power BI 使用
df = df.reset_index()

# Power BI 會自動把 df 當成資料表匯入
dataset = df
