from datetime import date
import matplotlib.pyplot as plt
import meteostat as ms

# 指定地點與時間範圍
POINT = ms.Point(24.161750241069935, 120.67625389154102) #台中
START = date(2025, 1, 1)
END = date(2025, 12, 31)

# 找附近的氣象站
stations = ms.stations.nearby(POINT, limit=4)
print(stations)

# 取得每日資料並插值
ts = ms.daily(stations, START, END)
df = ms.interpolate(ts, POINT).fetch()
print(df)

# 存成 CSV 檔案在指定資料夾
df.to_csv(r"C:\proj2\Meteostat_practice\TC_weather_data.csv", index=True)

# 畫圖：平均、最低、最高溫度
df.plot(y=[ms.Parameter.TEMP, ms.Parameter.TMIN, ms.Parameter.TMAX])
plt.show()
