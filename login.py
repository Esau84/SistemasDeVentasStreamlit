import streamlit as st
import streamlit_authenticator as stauth
import yaml
from yaml import SafeLoader

with open('./config/config.yaml') as file:
    config = yaml.load(file, Loader=SafeLoader)

authenticator = stauth.Authenticate(config['credentials'],
                                    config['cookie']['expiry_days'],
                                    config['cookie']['key'],
                                    config['cookie']['name']
                                    )

try:
    authenticator.login(
        location='main',
        max_login_attempts=5,
        max_concurrent_users=2,
        single_session=True,
        fields={'Form name':'Inicio de seion',
                'Username':'Usuario',
                'Password':'Contraseña',
                'Login':'Iniciar sesion',
                'Captcha':'Este captcha'}
    )
except Exception as ex:
    st.error(ex)
if st.session_state.get('authentication_status'):
    st.success("Inicio de sesion exitoso")
    st.switch_page("FormularioCopia")
elif st.session_state.get('authentication_status') is False:
    st.error("Inicio de sesion fallido. Verifica usuario o contraseña")
elif st.session_state.get('authentication_status') is None:
    st.info("Ingresa tus datos")
#st.info(st.session_state.get('authentification_status'))