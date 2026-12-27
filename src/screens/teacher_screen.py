import streamlit as st
import numpy as np
import pandas as pd
from src.database.config import supabase
from src.ui.base_layout import style_background_dashboard,style_base_layout
from src.components.header import header_dashboard
from src.components.footer import footer_dashboard
from src.database.db import teacher_check_exist,create_teacher,teacher_login,get_teacher_subjects,delete_subject,get_attendance_for_teacher
from src.components.dialogue_create_subject import create_subject_dialog
from src.components.dialog_add_photos import add_photos_dialog
from src.components.dialogue_share_subject import share_subject_dialog
from src.components.result_attendance_dialog import attendance_result_dialog
from src.components.dialog_attendance_voice import voice_attendance_dialog
from src.components.subject_card import subject_card
from src.pipeline.face_pipeline import predict_attendance
from datetime import datetime
def teacher_screen():
    style_background_dashboard()
    style_base_layout()
    if "teacher_data" in st.session_state:
        teacher_dashboard()

    elif "teacher_login_type" not in st.session_state or st.session_state.teacher_login_type=='Login':
        teacher_screen_login()
    elif st.session_state.teacher_login_type=="register":
        teacher_screen_Register()

def teacher_dashboard():
    """
        # FLOW BETWEEN teacher_screen() AND teacher_dashboard()
        #
        # 1. After successful teacher login, teacher's data is stored in:
        #    st.session_state["teacher_data"] = teacher_data
        #
        # 2. In teacher_screen(), this condition checks whether the
        #    "teacher_data" key exists in session_state:
        #    if "teacher_data" in st.session_state:
        #
        # 3. If the key exists, teacher_dashboard() is called.
        #
        # 4. Inside teacher_dashboard(), we retrieve the stored data:
        #    teacher_data = st.session_state.teacher_data
        #
        # 5. Now we can use teacher_data to access teacher details,
        #    such as name, email, or ID, and display the dashboard.
        #
        # IMPORTANT:
        # - teacher_screen() decides WHICH screen to display.
        # - teacher_dashboard() displays the teacher's dashboard.
        # - Both functions are connected through st.session_state.
        # - The key must be created during login before accessing its value.
    """
    teacher_data=st.session_state.teacher_data
    teacher_name=st.session_state.teacher_data["username"]
    c1,c2= st.columns(2,vertical_alignment='center',gap='xxlarge')
    with c1:
        header_dashboard()
    with c2:
        st.subheader(f"welcome Back {teacher_name}")
        if st.button('Logout',type='secondary',key='loginbackbin',shortcut="control+backspace"):
            st.session_state['is_logged_in']=False
            del st.session_state.teacher_data
            st.rerun()
    st.space()        
    st.space() 

    if "current_teacher_tab" not in st.session_state:
        st.session_state.current_teacher_tab="take_attendance"

    tab1, tab2, tab3= st.columns(3)
    with tab1:
        type1="primary" if st.session_state.current_teacher_tab=="take_attendance" else "tertiary"
        if st.button("Take Attendance",type=type1,width='stretch',icon=":material/ar_on_you:"):
            st.session_state.current_teacher_tab="take_attendance"
            st.rerun()
    with tab2:
        type2="primary" if st.session_state.current_teacher_tab=="manage_subjects" else "tertiary"
        if st.button("Manage Subjects",type=type2,width='stretch',icon=":material/book_ribbon:"):
            st.session_state.current_teacher_tab="manage_subjects"
            st.rerun()
    with tab3:
        type3="primary" if st.session_state.current_teacher_tab=="attendance_records" else "tertiary"
        if st.button("Attendance Records",type=type3,width='stretch',icon=":material/cards_stack:"):
            st.session_state.current_teacher_tab="attendance_records"
            st.rerun()
    st.divider()

    if st.session_state.current_teacher_tab=="take_attendance":
        teacher_tab_take_attendance()
    if st.session_state.current_teacher_tab=="manage_subjects":
        teacher_tab_manage_subjects()
    if st.session_state.current_teacher_tab=="attendance_records":
        teacher_tab_attendance_records()

    footer_dashboard()

def teacher_tab_take_attendance():
    teacher_id=st.session_state.teacher_data['teacher_id']
    st.header("Take AI attendance")

    if 'attendance_images' not in st.session_state:
        st.session_state.attendance_images=[]

    subjects=get_teacher_subjects(teacher_id)
    if not subjects:
        st.warning("you haven't creaed any subjects yet! Please create one to begin")
        return 

    subject_options={f"{s['name']} - {s['subject_code']}": s['subject_id'] for s in subjects}

    col1,col2=st.columns(2,vertical_alignment='bottom')
    with col1:
        selected_subect_labels=st.selectbox('select subject', options=list(subject_options.keys()))

    with col2:
        if st.button('Add Photos', type='primary',width='stretch',icon=':material/photo_prints:'):
            add_photos_dialog()
    selected_subjects_id=subject_options[selected_subect_labels]

    st.divider()
    if st.session_state.attendance_images:
        st.header("Added Photos")
        gallery_cols=st.columns(4)

    for idx,img in enumerate(st.session_state.attendance_images):
        with gallery_cols[idx %4]:
            st.image(img,width='stretch',caption=f'photo{idx+1}')
    c1,c2,c3= st.columns(3)
    has_photos=bool(st.session_state.attendance_images)
    with c1:
        if st.button("clear all photos",width='stretch',type='tertiary',icon=':material/delete:',disabled=not has_photos):
            st.session_state.attendance_images=[]
            st.rerun() 
    with c2:
        if st.button("Run face analysis",width='stretch',type='secondary',icon=':material/analytics:',disabled=not has_photos):
            with st.spinner("Deep scanning classroom photos"):
                all_detected_id={}
                for idx,img in enumerate(st.session_state.attendance_images):
                    img_np=np.array(img.convert('RGB'))
                    detected,_,_= predict_attendance(img_np)

                    if detected:
                        for sid in detected.keys():
                            student_id=int(sid)

                            all_detected_id.setdefault(student_id,[]).append(f"photos {idx+1}")
                enrolled_res=supabase.table("subject_students").select("*,students(*)").eq('subject_id',selected_subjects_id).execute()
                enrolled_students=enrolled_res.data

                results, attendance_to_log=[],[]
                if not enrolled_students:
                    st.warning("No student enrolled in this course")
                else:
                    # current_timestamp=datetime.now().strftime("%y-%m-%dT%H:%M:%S")
                    current_timestamp = datetime.now().isoformat()
                    for node in enrolled_students:
                        student=node['students']
                        sources=all_detected_id.get(int(student['student_id']),[])
                        is_present=len(sources)>0

                        results.append({
                            "Name":student['name'],
                            "ID":student['student_id'],
                            "source":",".join(sources) if is_present else"-",
                            "Status": "✅Present" if is_present else "❌ Absent"
                        })

                        attendance_to_log.append({
                            "student_id": student['student_id'],
                            "subject_id":selected_subjects_id,
                            "timestamp":current_timestamp,
                            "is_present":bool(is_present)
                        })
                attendance_result_dialog(pd.DataFrame(results),attendance_to_log)

    with c3:
        if st.button("Voice Attendance",width='stretch',type='tertiary',icon=':material/mic:'):
            voice_attendance_dialog(selected_subjects_id)
            
def teacher_tab_manage_subjects():
    teacher_id=st.session_state.teacher_data['teacher_id']
    c1,c2=st.columns(2)
    with c1:
        st.header("Manage Subjects")
    with c2:
        if st.button("Create New Subject",width='stretch'):
            create_subject_dialog(teacher_id)

    #list all subjects

    subjects=get_teacher_subjects(teacher_id)

    if subjects:
        for i, sub in enumerate(subjects):
            stats=[
                ("👥","STUDENTS",sub["total_students"]),
                ("🎒","CLASSES",sub["total_classes"])
            ]
            def footer_actions(current_sub=sub, idx=i):
                sub_id = current_sub.get('subject_id', idx)
                if st.button(f"Share Code {current_sub['name']}", key=f"share__{sub_id}_{idx}", icon=":material/share:", width='stretch'):
                    share_subject_dialog(current_sub["name"], current_sub["subject_code"])
                if st.button(f"Delete Subject ({current_sub['name']})", key=f"del__{sub_id}_{idx}", type="tertiary", icon=":material/delete_forever:", width='stretch'):
                    delete_subject(sub_id)
                    st.toast(f"Deleted {current_sub['name']} successfully")
                    import time
                    time.sleep(1)
                    st.rerun()
                st.space()

            subject_card(
                name=sub['name'],
                code=sub['subject_code'],
                section=sub['section'],
                stats=stats,
                footer_callback=footer_actions
            )
    else:
        st.info("NO SUBJECTS FOUND. CREATE ONE ABOVE")



def teacher_tab_attendance_records():
    st.header("Attendane Records")
    teacher_id = st.session_state.teacher_data['teacher_id']

    records = get_attendance_for_teacher(teacher_id)

    if not records:
        return
    
    data = []

    for r in records:
        ts = r.get('timestamp')

        data.append({
            "ts_group": ts.split(".")[0] if ts else None,
            "Time": datetime.fromisoformat(ts).strftime("%Y-%m-%d %I:%M %p") if ts else "N'A",
            "Subject": r['subjects']['name'],
            "Subject Code":r['subjects']['subject_code'],
            "is_present": bool(r.get('is_present', False))
        })


    df = pd.DataFrame(data)



    summary = (
        df.groupby(['ts_group', 'Time', 'Subject', 'Subject Code'])
        .agg(
            Present_Count = ('is_present', 'sum'),
            Total_Count =('is_present', 'count')
        ).reset_index()

    )

    summary['Attendance Stats'] = (
        "✅ " + summary['Present_Count'].astype(str) + " /"
        + summary['Total_Count'].astype(str) + ' Students'
    )

    display_df = ( summary.sort_values(by='ts_group' ,ascending=False)
                  [['Time', 'Subject', 'Subject Code', 'Attendance Stats']]
                  )
    
    st.dataframe(display_df, width='stretch', hide_index=True)






def login_teacher(username,password):
    if not username or not password:
        return False

    teacher=teacher_login(username,password)
    if teacher:
        st.session_state.user_role='teacher'
        st.session_state.teacher_data=teacher
        st.session_state.is_logged_in=True
        return True
    return False





def teacher_screen_login():
    c1,c2= st.columns(2,vertical_alignment='center',gap='xxlarge')
    with c1:
        header_dashboard()
    with c2:
        if st.button('Go back to Home',type='secondary',key='loginbackbin',shortcut="control+backspace"):
            st.session_state['login_type']=None
            st.rerun()


    st.header("Login Using Password",text_alignment='center')
    st.space()
    st.space()
    teacher_username=st.text_input("Enter Username",placeholder='harsh001')
    teacher_password=st.text_input("Enter Password",type='password',placeholder="Enter Password")
    st.divider()

    btcn1,btcn2=st.columns(2)
    with btcn1:
        if st.button('Login',icon=":material/passkey:", shortcut="control+enter",width='stretch'):
            if login_teacher(teacher_username,teacher_password):
                st.toast(f"Welcome Back! {teacher_username}",icon="👏")
                import time
                time.sleep(2)
                st.rerun()
            else:
                st.error("Invalid Username")


    with btcn2:
        if st.button('Register Instead',type="primary",icon=":material/passkey:",width='stretch'):
            st.session_state.teacher_login_type='register'



    footer_dashboard()
def register_teacher(teacher_username,teacher_name,teacher_pass,teacher_pass_confirm):
    if not teacher_username or not teacher_name or not teacher_pass:
        return False, "ALL FIELDS ARE REQUIRED"
    if teacher_check_exist(teacher_username):
        return False,'Username already taken'
    if teacher_pass!=teacher_pass_confirm:
        return False ,"Password don't match"
    try:
        create_teacher(teacher_username,teacher_pass,teacher_name)
        return True,'succesfully Created ! Login Now'
    except Exception as e:
        return False,"unexpected error occur"

    
    
     
    
def teacher_screen_Register():
    c1,c2= st.columns(2,vertical_alignment='center',gap='xxlarge')
    with c1:
        header_dashboard()
    with c2:
        if st.button('Go back to Home',type='secondary',key='loginbackbtn',shortcut="control+backspace"):
            st.session_state['login_type']=None
            st.rerun()

    st.header("Register Your Profile",text_alignment='center')
    st.space()
    st.space()
    teacher_username=st.text_input("Enter Username",placeholder='harsh001')
    teacher_name=st.text_input("Enter Your name",placeholder='harsh')
    teacher_password=st.text_input("Enter Password",type='password',placeholder="Enter Password")
    teacher_password_confirm=st.text_input("Confirm Password",type='password',placeholder="Confirm Your Password")
    st.divider()

    btcn1,btcn2=st.columns(2)
    with btcn1:
        if st.button('Register',icon=":material/passkey:", shortcut="control+enter",width='stretch'):
            success,message=register_teacher(teacher_username,teacher_name,teacher_password,teacher_password_confirm)
            if success:
                st.success(message)
                import time
                time.sleep(2)
                st.session_state.teacher_login_type='Login'
                st.rerun()
            else:
                st.error(message)
    with btcn2:
        if st.button('Login Instead',type="primary",icon=":material/passkey:",width='stretch'):
            st.session_state.teacher_login_type='Login'
            st.rerun()



    footer_dashboard()


