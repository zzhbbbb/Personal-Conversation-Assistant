import streamlit as st

##页面配置
st.set_page_config(
    page_title="这是一个streamlit样例",
    page_icon="🧊",
    ##整个网页的布局
    layout="wide",
    #侧边栏的状态
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://www.bilibili.com/',
        'Report a bug': "https://www.douyin.com",
        'About': "这个是不是非常好用呢"
    }
)


#三个等级的标题
st.title("一级标题-石头人来了", width="stretch", text_alignment="left")

st.header("二级标题-压缩来了")

st.subheader("三级标题盲僧来了")

#文字
st.write("北京交通大学是教育部直属的全国重点大学，由教育部、交通运输部、北京市人民政府和中国国家铁路集团有限公司共建，位列国家“211工程”、“985工程优势学科创新平台”及“双一流”建设高校行列")

st.write("学校历史可追溯至1896年，前身是清政府创办的铁路管理传习所，是中国近代铁路管理、电信教育的发祥地。1950年，毛泽东主席亲笔题写了“北方交通大学”校名，2003年恢复使用“北京交通大学”校名。")

st.write("学校地处北京海淀区“学府胜地”，西直门校区毗邻二环，是离天安门最近的重点大学之一。目前已形成“一校多区”格局，并在山东威海设有校区，雄安新校区也已开启大规模建设。")

st.write("历经双甲子发展，北交大形成了以信息、管理等学科为优势，以交通科学与技术为特色，工、管、经、理、文、法、哲等多学科协调发展的培养体系。学校全面参与了青藏铁路、高速铁路、城市轨道交通等国家重大工程，为服务国家战略和行业发展做出了重要贡献。")


#图、视频、音频
# st.image("tu-shipin/1.png",width=200)
# st.image(r"D:\pythonProject\learncode\learnDemo3\tu-shipin\1.png",width=200)

st.image(r"D:\pythonProject\learncode\learnDemo3\tu-shipin\3.jpg")

st.audio(r"D:\pythonProject\learncode\learnDemo3\tu-shipin\4.m4a")

st.video(r"D:\pythonProject\learncode\learnDemo3\tu-shipin\2.mp4")

##logo
st.logo(r"D:\pythonProject\learncode\learnDemo3\tu-shipin\1.png")

##表格


df = {"姓名":["kennys","niko","monsey","jee"],
      "major数量":[1,0,0,0],
      "当前战斗力":[70,85,90,70]}
st.table(df)

##输入的东西

name = st.text_input("请选择你的英雄")
st.write(f"你选择了{name},真是个明智的选择")

password = st.text_input("你的银行卡密码多少",type = "password")

st.write(f"我知道你的密码是{password}了")

##单选按钮  index表示默认选谁
choice=st.radio("你是gay么",["yes","no"],index = 1)
if choice=="yes":
    st.write("我就知道，你个死gay")
else:
    st.write(f"你选择了{choice}?放屁，你就是gay")
