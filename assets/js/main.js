// ricehuskproducts.com — 轻量交互，无外部依赖
(function () {
  // 产品询盘 CTA 带 ?product=CODE 时，预填到联系表单
  var params = new URLSearchParams(window.location.search);
  var code = params.get('product');
  if (code) {
    var pf = document.querySelector('.cform input[name="product"]');
    if (pf) pf.value = code;
  }

  // 询盘表单 -> Web3Forms（收件邮箱在 Web3Forms 后台绑定，站点展示邮箱见 COMPANY.email）
  var form = document.getElementById('inquiry-form');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var ok = document.getElementById('form-ok');
      var name = form.querySelector('[name=name]').value.trim();
      var email = form.querySelector('[name=email]').value.trim();
      var msg = form.querySelector('[name=message]').value.trim();
      if (!name || !email || !msg) { alert('Please fill in Name, Email and Message.'); return; }
      var key = (form.querySelector('[name=access_key]').value || '').trim();
      var product = form.querySelector('[name=product]') ? form.querySelector('[name=product]').value : '';
      var data = {
        access_key: key,
        name: name,
        email: email,
        company: form.querySelector('[name=company]') ? form.querySelector('[name=company]').value : '',
        product: product,
        message: msg,
        subject: 'ricehuskproducts.com enquiry — ' + name
      };
      fetch('https://api.web3forms.com/submit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(data)
      }).then(function (r) { return r.json(); }).then(function (res) {
        if (res.success) {
          if (ok) { ok.textContent = 'Thanks — your enquiry has been sent. We will reply by email.'; ok.style.display = 'block'; }
          form.reset();
        } else {
          alert('Submission failed. Please email sophiexue@kaixinkeji.cn directly.');
        }
      }).catch(function () {
        alert('Network error. Please email sophiexue@kaixinkeji.cn directly.');
      });
    });
  }
})();
