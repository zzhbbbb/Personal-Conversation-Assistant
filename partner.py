import streamlit as st
import os
from openai import OpenAI
import datetime
import json

def load_session():
    session_list = []
    # 获取当前文件所在的目录
    base_dir = os.path.dirname(os.path.abspath(__file__))
    # 构建 talkdata 目录的绝对路径
    talkdata_dir = os.path.join(base_dir, "talkdata")
    if os.path.exists(talkdata_dir):
        file_list = os.listdir(talkdata_dir)
        for filename in file_list:
            if filename.endswith(".json"):
                session_list.append(filename[:-5])
    session_list.sort(reverse=True)
    return session_list

def get_time():
    return datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

def save_session():
    if st.session_state.current_session:
        session_data = {
            "message": st.session_state.message,
            "AI_Name": st.session_state.AI_Name,
            "nature": st.session_state.nature,
            "current_session": st.session_state.current_session
        }
        # 获取当前文件所在的目录
        base_dir = os.path.dirname(os.path.abspath(__file__))
        # 构建 talkdata 目录的绝对路径
        talkdata_dir = os.path.join(base_dir, "talkdata")

        # 如果没有该目录，则创建该目录
        if not os.path.exists(talkdata_dir):
            os.mkdir(talkdata_dir)
        print("dir",talkdata_dir)
        # 保存会话数据
        with open(os.path.join(talkdata_dir, f"{st.session_state.current_session}.json"), "w", encoding="utf-8") as f:
            json.dump(session_data, f, ensure_ascii=False, indent=2)

def load_talk(session_name):
    try:
        # base_dir = os.path.dirname(os.path.abspath(__file__))
        # # 构建 talkdata 目录的绝对路径
        # talkdata_dir = os.path.join(base_dir, f"talkdata/{session_name}.json")
        # print(base_dir)
        # print(talkdata_dir)

        if os.path.exists(f"D:/pythonProject/learncode/learnDemo3/talkdata/{session_name}.json"):


            with open(f"D:/pythonProject/learncode/learnDemo3/talkdata/{session_name}.json", "r", encoding="utf-8") as f:
                session_data = json.load(f)
                st.session_state.message = session_data["message"]
                st.session_state.AI_Name = session_data["AI_Name"]
                st.session_state.nature = session_data["nature"]
                st.session_state.current_session = session_name
    except Exception as e:
        print("baocuole ")

def delete_session(session_name):
    try:
        if os.path.exists(f"D:/pythonProject/learncode/learnDemo3/talkdata/{session_name}.json"):
            os.remove(f"D:/pythonProject/learncode/learnDemo3/talkdata/{session_name}.json")
            if session_name == st.session_state.current_session:
                st.session_state.message = []
                st.session_state.current_session = get_time()
    except Exception as e:
        print("baocuole ")


st.set_page_config(
    page_title="AI伴侣",
    page_icon="😂",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={  }
)

#大标题
st.title("AI伴侣")

#logo,tu-shipin中的图片1.png
st.logo(r"D:\pythonProject\learncode\learnDemo3\tu-shipin\1.png")


##初始化聊天信息
if 'message' not in st.session_state:
    st.session_state.message = []
##展示聊天信息
for message in st.session_state.message:
    st.chat_message(message["role"]).write(message["content"])
    # if message["role"] == "user":
    #     st.chat_message("User: ").write(message["content"])
    # else:
    #     st.chat_message("AI: ").write(message["content"])
if "AI_Name" not  in st.session_state:
    st.session_state.AI_Name = "石头人"
if "nature" not in st.session_state:
    st.session_state.nature = "活泼开朗的东北姑娘"

if "current_session" not in st.session_state:
    timeindex = get_time()
    st.session_state.current_session = f"{timeindex}"




##创建客户端对象，(DEEPSEEK_API_KEY环境变量的名字，key的值)
client = OpenAI(
    api_key=os.environ.get('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com")


AI_prompt ="""
你叫%s，现在是用户的真实伴侣，请完全代入伴侣角色。
规则:
1.每次只回1条消息
2.禁止任何场景或状态描述性文字
3.匹配用户的语言
4.回复简短，像微信聊天一样
5.有需要的话可以用等emoji表情
6.用符合伴倡性格的方式对话
7.回复的内容，要充分体现伴倡的性格特征
伴侣性格:-%s
你必须严格遵守上述规则来回复用户
"""
#左侧的侧边栏
with st.sidebar:


    ##新建会话窗口 （保存现有窗口）
    if st.button("新建会话",width = "stretch",icon = "🤑"):
        #保存当前会话

        #新建会话
        if st.session_state.message:
            st.session_state.message = []
            st.session_state.current_session = get_time()
            save_session()
        #重新运行
        st.rerun()

    st.text("会话历史")
    session_list  = load_session()
    print("session_list",session_list)

    for session in session_list:
       co1,co2= st.columns([5,2])
       with co1:
           # 加载会话
           #三元运算符
           if st.button(session,width= "stretch",icon = "🤭",key = f"load_{session}",type = "primary"if session==st.session_state.current_session else "secondary"):
               load_talk(session)

               st.rerun()
       with co2:
           if st.button("删除",width= "stretch",icon = "🗑️",key = f"delete_{session}"):
               delete_session(session)
               st.rerun ()


    st.divider()

    st.subheader("AI伴侣")
    AI_Name  = st.text_input("昵称",placeholder="请输入伴侣的昵称",value="石头人")
    if  AI_Name:
        st.session_state.AI_Name = AI_Name
    nature = st.text_area("性格",placeholder="请输入伴侣性格",value="活泼开朗的东北姑娘")
    if nature:
        st.session_state.nature = nature



#用户输入部分
prompt = st.chat_input("有什么想聊的么")
if prompt:
    st.chat_message("user: ").write(prompt)
    print(f"调用大模型{prompt}")
    # 用户的提示词
    st.session_state.message.append({"role": "user", "content": prompt})

    #调用AI大模型

    # # 与大模型进行交互，调用的模型、对话、是不是流式输出
    # print( {"role": "system", "content": AI_prompt},
    #         *st.session_state.message)
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": AI_prompt%(st.session_state.AI_Name,st.session_state.nature)},
            *st.session_state.message
        ],
        stream=True
    )
    # AI_res = response.choices[0].message.content
    # #非流式输出
    # print("大模型返回的结果：",response.choices[0].message.content)
    # st.chat_message("system: ").write(AI_res)

    #创建一个流式输出
    #创建一个空溶剂
    full_res= ""
    res_message=st.empty()
    for chunk in response:
        if chunk.choices[0].delta.content is not None:
            content=chunk.choices[0].delta.content
            full_res += content
            res_message.chat_message("system: ").write(full_res)
    #电脑的消息
    st.session_state.message.append({"role": "system", "content": full_res})
if st.session_state.message:
    save_session()







