import streamlit as st

# --- 页面设置 ---
st.set_page_config(page_title="Ch5-6-3: 超额性质", layout="centered")

# --- 侧边栏：老师模式 ---
st.sidebar.title("🔧 调试设置")
unlock_all = st.sidebar.checkbox("我是老师 (一键解锁所有关卡)", value=False)

# --- 初始化状态 ---
if 'level_exc' not in st.session_state:
    st.session_state.level_exc = 1 
if 'q_status_exc' not in st.session_state:
    st.session_state.q_status_exc = {} 

# --- 核心函数 ---
def create_question(q_id, q_text, options, correct_idx, recall_title, recall_content):
    st.markdown(f"#### Q{q_id}: {q_text}")
    key = f"q_{q_id}_exc"
    user_choice = st.radio("请选择：", options, key=key, index=None)
    submit = st.button(f"提交 Q{q_id}", key=f"btn_{q_id}_exc")
    
    is_correct = False
    if submit and user_choice:
        if options.index(user_choice) == correct_idx:
            st.success("✅ 正确！")
            st.session_state.q_status_exc[q_id] = True
            is_correct = True
        else:
            st.error("❌ 错误")
            st.session_state.q_status_exc[q_id] = False
            with st.expander(f"💡 {recall_title} (点我补课)", expanded=True):
                st.info(recall_content)
    elif st.session_state.q_status_exc.get(q_id, False):
        st.success("✅ 已通过")
        is_correct = True
    st.markdown("---")
    return is_correct

# --- 标题区 ---
st.title("📊 第五章 第6节(3)：超额性质")
st.write("真实 = 理想 + 超额。超额性质 ($M^E$) 是衡量溶液“不理想程度”的直接标尺。")
st.info("🎯 **任务**：区分 $M^E$ 与 $\\Delta M_{mix}$，掌握 $G^E$ 与 $\\gamma$ 的核心关系。")

# ==========================================
# 关卡 1：定义与辨析 (Definition) - 4题
# ==========================================
st.header("第一关：找茬游戏 🔍")
st.caption("这一关有4道题，帮你理清“超额”和“混合变化”的纠葛。")

# Q1: 超额性质的定义
q1_ok = create_question(
    q_id=1,
    q_text="超额性质 $M^E$ 的数学定义是：真实溶液性质 $M$ 减去____？",
    options=[
        "纯组分性质之和 (Σ xi * Mi)",
        "同温同压同组成下的理想溶液性质 (M_ideal_soln)",
        "同温同压下的理想气体性质 (M_ideal_gas)",
        "0"
    ],
    correct_idx=1,
    recall_title="参照系是理想溶液",
    recall_content="**Excess = Real - Ideal Solution**\n\n"
                   "$M^E \\equiv M - M^{id}$\n"
                   "注意：这里的 $M^{id}$ 指的是符合 Lewis-Randall 规则或 Henry 定律的理想溶液，而不是理想气体。"
)

# Q2: 体积与焓 (V & H)
q2_ok = create_question(
    q_id=2,
    q_text="对于体积 $V$ 和焓 $H$，理想溶液的混合变化为 0 ($\\Delta V_{mix}^{id}=0, \\Delta H_{mix}^{id}=0$)。因此，它们的超额性质 $V^E$ 和 $H^E$ 等于：",
    options=[
        "0",
        "它们对应的混合性质变化 (ΔV_mix, ΔH_mix)",
        "无穷大",
        "纯组分性质"
    ],
    correct_idx=1,
    recall_title="V和H的特权",
    recall_content="**数值相等，概念不同**\n\n"
                   "因为 $V^E = V_{real} - V_{id}$\n"
                   "而 $V_{id} = \\sum x_i V_i$ (理想混合无体积变化)\n"
                   "所以 $V^E = V_{real} - \\sum x_i V_i = \\Delta V_{mix}$\n"
                   "同理 $H^E = \\Delta H_{mix}$ (混合热)。"
)

# Q3: 熵与吉布斯能 (S & G)
q3_ok = create_question(
    q_id=3,
    q_text="对于熵 $S$ 和吉布斯能 $G$，理想溶液混合时**有**变化 (如 $\\Delta S_{mix}^{id} > 0$)。那么 $S^E$ 等于 $\\Delta S_{mix}$ 吗？",
    options=[
        "相等",
        "不相等，S^E = ΔS_mix - ΔS_mix_ideal",
        "不相等，S^E = 0",
        "无法判断"
    ],
    correct_idx=1,
    recall_title="S和G不一样！",
    recall_content="**要扣除理想混合项**\n\n"
                   "理想混合自带熵增 $\\Delta S_{mix}^{id} = -R \\sum x_i \\ln x_i$。\n"
                   "超额熵 $S^E$ 是真实熵变比这个理想熵变“多出来”的部分。\n"
                   "所以 $S^E \\neq \\Delta S_{mix}$，而是差了一个理想混合项。"
)

# Q4: 理想溶液的超额性质
q4_ok = create_question(
    q_id=4,
    q_text="如果一个溶液本身就是理想溶液，那么它的所有超额性质 $M^E$ (V^E, H^E, S^E, G^E) 等于？",
    options=[
        "0",
        "1",
        "RT",
        "纯组分性质"
    ],
    correct_idx=0,
    recall_title="理想即零",
    recall_content="**没有偏差**\n\n"
                   "既然 $M^E$ 定义为“真实 - 理想”。\n"
                   "如果真实 = 理想，那么 $M^E$ 必须全为 0。\n"
                   "这也是判断溶液是否理想的最直接标准。"
    )

# --- 判定 1 ---
if (q1_ok and q2_ok and q3_ok and q4_ok) or unlock_all:
    if st.session_state.level_exc < 2:
        st.session_state.level_exc = 2
    st.success("🎉 第一关通关！看来你已经分清了“混合变化”和“超额偏差”。")
else:
    st.warning("🔒 下一关已锁定。")

# ==========================================
# 关卡 2：核心联系 (G^E & Activity)
# ==========================================
if st.session_state.level_exc >= 2 or unlock_all:
    st.header("第二关：活度系数的母函数 🤱")
    st.caption("为什么我们拼命算 $G^E$？因为它能生出 $\\gamma$。")

    # Q5: 根本关系式
    q5_ok = create_question(
        q_id=5,
        q_text="超额吉布斯能 $G^E$ 与活度系数 $\\gamma_i$ 的根本关系是：",
        options=[
            "G^E / RT = Σ xi * ln(γi)",
            "G^E = RT * Σ xi * γi",
            "G^E = Σ xi * ln(γi)",
            "G^E = ln(Σ xi * γi)"
        ],
        correct_idx=0,
        recall_title="Generating Function",
        recall_content="**核心考点**\n\n"
                   "这是本章最重要的公式之一。\n"
                   "$G^E/RT = \\sum x_i \\ln \\gamma_i$\n"
                   "它告诉我们：只要知道全组分的 $\\gamma_i$，就能算出 $G^E$；反之，如果我们有 $G^E$ 的模型 (如 Margules)，求导就能算出 $\\gamma_i$。"
    )

    # Q6: 偏摩尔性质
    q6_ok = create_question(
        q_id=6,
        q_text="如果把 $n G^E / RT$ 看作一个整体性质，那么 $\\ln \\gamma_i$ 实际上是这个性质的：",
        options=[
            "偏摩尔性质 (Partial Molar Property)",
            "导数",
            "积分",
            "平均值"
        ],
        correct_idx=0,
        recall_title="数学本质",
        recall_content="**偏摩尔关系**\n\n"
                   "$\\ln \\gamma_i = [\\frac{\\partial (n G^E/RT)}{\\partial n_i}]_{T,P,n_j}$\n"
                   "这句话很绕，但意思很简单：$\\ln \\gamma_i$ 就是 $G^E/RT$ 的偏摩尔性质。\n"
                   "这意味着它们必须满足 Gibbs-Duhem 方程：$\\sum x_i d\\ln\\gamma_i = 0$。"
    )

    if (q5_ok and q6_ok) or unlock_all:
        if st.session_state.level_exc < 3:
            st.session_state.level_exc = 3
        st.success("🎉 第二关通关！你掌握了从宏观($G^E$)到微观($\\gamma$)的钥匙。")
    else:
        st.warning("🔒 最终关已锁定。")

# ==========================================
# 关卡 3：物理意义与应用
# ==========================================
if st.session_state.level_exc >= 3 or unlock_all:
    st.header("第三关：冷暖自知 🌡️")
    st.caption("这些数学符号背后，是真实的物理现象。")

    # Q7: 混合热 H^E
    q7_ok = create_question(
        q_id=7,
        q_text="我们在实验室混合两种液体，发现烧杯变热了（放热）。这意味着该体系的超额焓 $H^E$：",
        options=[
            "> 0 (正值)",
            "< 0 (负值)",
            "= 0",
            "无法判断"
        ],
        correct_idx=1,
        recall_title="放热为负",
        recall_content="**H^E = Heat of Mixing**\n\n"
                   "放热意味着系统的能量降低了，释放给了环境。\n"
                   "所以 $\\Delta H_{mix} < 0$，即 $H^E < 0$。\n"
                   "这通常暗示分子间有较强的吸引作用（如形成氢键）。"
    )

    # Q8: G^E 的正负
    q8_ok = create_question(
        q_id=8,
        q_text="对于大多数正偏差溶液（$\\gamma_i > 1$），其超额吉布斯能 $G^E$ 通常为____。如果 $G^E$ 很大，可能会发生____。",
        options=[
            "正值，液液分层 (LLE)",
            "负值，完全互溶",
            "0，理想溶液",
            "正值，固化"
        ],
        correct_idx=0,
        recall_title="不稳定导致分家",
        recall_content="**强扭的瓜不甜**\n\n"
                   "$\\gamma > 1$ (正偏差) $\\implies \\ln \\gamma > 0 \\implies G^E > 0$。\n"
                   "如果 $G^E$ 太大，说明混合后的吉布斯能比分开时高太多，系统很不稳定。\n"
                   "为了降低能量，系统会自动分成两相（液液分层），这就是 LLE 的热力学起源。"
    )

    if (q7_ok and q8_ok) or unlock_all:
        st.success("🏆 全通关！\n\n"
                   "总结：\n"
                   "1. **公式**：$M^E = M_{real} - M_{ideal\_soln}$。\n"
                   "2. **特例**：$V^E, H^E$ 等于混合变化，但 $G^E, S^E$ 不等于。\n"
                   "3. **桥梁**：$G^E$ 是 $\\gamma$ 的总管，知道 $G^E$ 就能算出一切 VLE 数据。")
