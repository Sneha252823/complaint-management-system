
const wrapper = document.queryselector('.wrapper');
const registerLink = document.queryselector('.register-link');
const loginLink = document.queryselector('.login-link');

registerLink.onclick = () => {
    wrapper.classlist.add('active');
}