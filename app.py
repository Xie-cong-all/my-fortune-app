import streamlit as st
import random

# 1. 设置页面标题和图标 (在手机上看会很漂亮)
st.set_page_config(
    page_title="🔮 每日运势",
    page_icon="🔮",
    layout="centered"
)

# 2. 准备运势数据库
good_luck = ["大吉大利", "万事顺遂", "如有神助", "步步高升", "心想事成", "欧气满满"]
normal_luck = ["平平淡淡", "稳扎稳打", "小确幸", "按部就班", "静待花开", "未来可期"]
bad_luck = ["稍安勿躁", "谨言慎行", "韬光养晦", "以退为进", "明日可期", "水逆退散"]

# 3. 设计界面标题
st.title("🔮 每日运势生成器")
st.write("输入你的名字和想测的事情，看看今天运气如何！✨")

# 4. 创建输入框
with st.form("fortune_form"):
    name = st.text_input("👤 你的名字", placeholder="例如：小明")
    wish = st.text_input("🌟 想测什么", placeholder="例如：今天的财运 / 考试运")
    
    # 提交按钮
    submitted = st.form_submit_button("🔮 开始算命", use_container_width=True)

# 5. 逻辑处理
if submitted:
    if not name or not wish:
        st.error("⚠️ 请填写名字和想测的内容哦！")
    else:
        # 随机算法
        luck_level = random.choice(["大吉", "中吉", "小吉", "平", "凶"])
        
        if luck_level == "大吉":
            message = random.choice(good_luck)
            score = random.randint(90, 100)
            color = "#FFD700" # 金色
            emoji = "🏆"
        elif luck_level == "凶":
            message = random.choice(bad_luck)
            score = random.randint(10, 40)
            color = "#FF6347" # 红色
            emoji = "🌧️"
        else:
            message = random.choice(normal_luck)
            score = random.randint(50, 89)
            color = "#4CAF50" # 绿色
            emoji = "🍀"

        # 显示结果卡片
        st.success(f"**{name}** 的 **{wish}** 运势报告已出炉！")
        
        # 用漂亮的格式展示结果
        st.markdown(f"""
        <div style="background-color: {color}; padding: 20px; border-radius: 10px; color: white; text-align: center;">
            <h2 style="margin:0;">{emoji} {luck_level}</h2>
            <h1 style="margin:10px 0;">{score} 分</h1>
            <p style="font-size: 18px; margin:0;">💡 建议：{message}</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.balloons() # 放个烟花庆祝一下！