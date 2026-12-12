import streamlit as st          
st.set_page_config(
    page_title="lakshya sen",
    page_icon="logo.png",
    layout="wide"
    )

st.title("Badmition Info")

tab1,tab2,tab3,tab4=st.tabs(["ongoing events","upcoming events","connect with us","videos"])

with tab1:
    st.subheader("Ongoing events and events in december 2026")

    s1,s2,s3,s4,s5=st.columns(5)

    with s1:
        st.write("Dates")

    with s2:
        st.write("Tournament")

    with s3:
        st.write("Category")

    with s4:
        st.write("location")

    with s5:
        st.write("prize money")

    q1,q2,q3,q4,q5=st.columns(5)

    with q1:
        st.write("December 1 – 6, 2026")

    with q2:
        st.write("YONEX-SUNRISE Guwahati Masters")

    with q3:
        st.write("BWF Tour Super 100")

    with q4:
        st.write("Guwahati, India")

    with q5:
        st.write("$120,000")

    w1,w2,w3,w4,w5=st.columns(5)

    with w1:
        st.write("December 8 – 13, 2026")

    with w2:
        st.write("Odisha Masters")

    with w3:
        st.write("BWF Tour Super 100")

    with w4:
        st.write("Cuttack, India")

    with w5:
        st.write("$120,000")

    e1,e2,e3,e4,e5=st.columns(5)

    with e1:
        st.write("December 9 – 13, 2026")

    with e2:
        st.write("HSBC BWF World Tour Finals")

    with e3:
        st.write("BWF World Tour Finals round 1")

    with e4:
        st.write("Hangzhou, China")

    with e5:
        st.write("$3,500,000")

with tab2:
    st.subheader("Upcoming Events")

    r1,r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13,r14=st.columns(14)

    with r1:
        st.write("Badminton Asia Mixed Team Championships")

    with r2:
        st.write("Sudirman Cup")

    with r3:
        st.write("World Badminton Championships")

    with r4:
        st.write("PETRONAS Malaysia Open")

    with r5:
        st.write("Yonex Sunrise India Open")

    with r6:
        st.write("Indonesia Masters")

    with r7:
        st.write("Thailand Masters")

    with r8:
        st.write("German Open")

    with r9:
        st.write("All England Open")

    with r10:
        st.write("Swiss Open")

    with r11:
        st.write("Orléans Masters")

    with r12:
        st.write("All India Junior Ranking Badminton Tournament")

    with r13:
        st.write("All India Masters Ranking Badminton Tournaments")

    with r14:
        st.write("All India Senior Ranking Badminton Tournament")

    t1,t2,t3,t4,t5,t6,t7,t8,t9,t10,t11,t12,t13,t14=st.columns(14)

    with t1:
        st.write("Jan 12 – Jan 17")

    with t2:
        st.write("Apr 21 – May 2")

    with t3:
        st.write("Jul 14 – Jul 25")

    with t4:
        st.write("Jan 21 – Jan 31")

    with t5:
        st.write("Feb 2 – Feb 7")

    with t6:
        st.write("Feb 9 – Feb 14")

    with t7:
        st.write("Feb 16 – Feb 21")

    with t8:
        st.write("Feb 23 – Feb 28")

    with t9:
        st.write("Mar 4 – Mar 14")

    with t10:
        st.write("Mar 16 – Mar 21")

    with t11:
        st.write("Mar 23 – Mar 28")

    with t12:
        st.write("Dec 17 – Dec 24")

    with t13:
        st.write("Jun 29 – Jul 4")

    with t14:
        st.write("Jan 30 – Feb 6")

with tab3:
    st.title("connect with us")
    st.write("Rohan Patel,")
    st.write("B-402, Shivalik Residency,")
    st.write("SG Highway, Bodakdev,")
    st.write("Ahmedabad, Gujarat 380054")
    st.write("Phone: +91 98250 12345")
    st.write("crispstar@gmail.com")
    a1,a2=st.columns(2)
    with a1:
        st.image("123.png")

    with a2:
        firstname=st.text_input("enter your name")
        lastname=st.text_input("enter your surname")

        email=st.text_input("enter your email")

        address=st.text_area("enter your address")

        if st.button("submit"):
            st.success("thank you")

with tab4:
    st.video("https://youtu.be/Z9_QVfLUKMk?si=Lds3g7L3-M86GjOA", width=450)
    st.video("https://youtu.be/mNzKBvd_kpo?si=_cqqILxuWDq_o6wf", width=450)
    st.video("https://youtu.be/Dt7_8CsN_4E?si=oaMIiJn8xUY6BA7A", width=450)
