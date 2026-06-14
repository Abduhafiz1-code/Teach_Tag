const { createApp, ref, reactive } = Vue;

createApp({
  setup() {
    const register = reactive({ username: '', email: '', password: '', is_teacher: false });
    const registerResult = ref(null);

    const login = reactive({ username: '', password: '' });
    const loginResult = ref(null);

    const payment = reactive({ user_id: null, amount: null, currency: 'USD', transaction_id: '' });
    const paymentResult = ref(null);

    const listUserId = ref(null);
    const payments = ref([]);
    const paymentsFetched = ref(false);

    const doRegister = async () => {
      registerResult.value = null;
      try {
        const res = await fetch('/api/accounts/register/', {
          method: 'POST', headers: {'Content-Type': 'application/json'},
          body: JSON.stringify(register)
        });
        registerResult.value = await res.json();
      } catch (e) { registerResult.value = { error: e.message } }
    };

    const doLogin = async () => {
      loginResult.value = null;
      try {
        const res = await fetch('/api/accounts/login/', {
          method: 'POST', headers: {'Content-Type': 'application/json'},
          body: JSON.stringify(login)
        });
        loginResult.value = await res.json();
      } catch (e) { loginResult.value = { error: e.message } }
    };

    const createPayment = async () => {
      paymentResult.value = null;
      try {
        const res = await fetch('/api/payments/create/', {
          method: 'POST', headers: {'Content-Type': 'application/json'},
          body: JSON.stringify(payment)
        });
        paymentResult.value = await res.json();
      } catch (e) { paymentResult.value = { error: e.message } }
    };

    const listPayments = async () => {
      payments.value = [];
      paymentsFetched.value = false;
      try {
        const res = await fetch(`/api/payments/list/?user_id=${encodeURIComponent(listUserId.value)}`);
        const data = await res.json();
        if (data.ok) payments.value = data.payments || [];
        paymentsFetched.value = true;
      } catch (e) { paymentsFetched.value = true }
    };

    return { register, registerResult, doRegister, login, loginResult, doLogin, payment, paymentResult, createPayment, listUserId, payments, paymentsFetched, listPayments };
  }
}).mount('#app');
