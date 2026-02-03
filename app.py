from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

# -------------------- CONFIG --------------------
PHONE_API_KEY = "YOUR_API_KEY_HERE"  # optional (phone lookup)

# -------------------- IP TRACKER --------------------
def track_ip_data(ip=""):
    try:
        return requests.get(f"https://ipinfo.io/{ip}/json", timeout=10).json()
    except:
        return None

# -------------------- PHONE LOOKUP --------------------
def phone_lookup(number):
    try:
        url = "http://apilayer.net/api/validate"
        params = {
            "access_key": PHONE_API_KEY,
            "number": number,
            "format": 1
        }
        return requests.get(url, params=params, timeout=10).json()
    except:
        return None

# -------------------- HTML PAGE --------------------
page = """
<!DOCTYPE html>
<html>
<head>
<title>IP & Phone Tracker</title>
<style>
body {
    background:black;
    color:#00ff00;
    font-family:Consolas;
    text-align:center;
}
input, button {
    padding:10px;
    margin:5px;
    background:#111;
    color:white;
    border:1px solid #00ff00;
}
button {
    background:#00ff00;
    color:black;
    cursor:pointer;
}
.box {
    width:650px;
    margin:15px auto;
    border:1px solid #00ff00;
    padding:15px;
    text-align:left;
}
.about {
    margin-top:30px;
    padding:15px;
    border-top:1px solid #00ff00;
    font-size:14px;
}
hr { border:1px solid #00ff00; }
</style>
</head>

<body>

<h1>IP & PHONE TRACKER</h1>

<form method="post">

<h3>🌐 IP Tracker</h3>
<input type="text" name="ip" placeholder="Enter IP (blank = your IP)">
<button type="submit" name="action" value="ip">Track IP</button>

<hr>

<h3>📱 Phone Number Lookup</h3>
<input type="text" name="phone" placeholder="+14158586273">
<button type="submit" name="action" value="phone">Lookup Phone</button>

</form>

{% if ip %}
<div class="box">
<b>IP RESULTS</b><br><br>
IP Address : {{ ip.ip }}<br>
City       : {{ ip.city }}<br>
Region     : {{ ip.region }}<br>
Country    : {{ ip.country }}<br>
ISP        : {{ ip.org }}<br>
Timezone   : {{ ip.timezone }}<br>
</div>
{% endif %}

{% if phone %}
<div class="box">
<b>PHONE RESULTS</b><br><br>
Valid      : {{ phone.valid }}<br>
Number     : {{ phone.international_format }}<br>
Country    : {{ phone.country_name }}<br>
Carrier    : {{ phone.carrier }}<br>
Line Type  : {{ phone.line_type }}<br>
</div>
{% endif %}

<div class="about">
<b>ABOUT</b><br><br>
This tool is built for educational purposes only.<br>
It demonstrates the use of public APIs for IP and phone number lookup.<br><br>
<b>Designed and Developed by: ANKIT SAINI</b>
</div>

</body>
</html>
"""

# -------------------- ROUTE --------------------
@app.route("/", methods=["GET", "POST"])
def index():
    ip_data = None
    phone_data = None

    if request.method == "POST":
        action = request.form.get("action")

        if action == "ip":
            ip = request.form.get("ip")
            ip_data = track_ip_data(ip)

        elif action == "phone":
            number = request.form.get("phone")
            phone_data = phone_lookup(number)

    return render_template_string(page, ip=ip_data, phone=phone_data)

# -------------------- RUN --------------------
if __name__ == "__main__":
    print("Server running at http://127.0.0.1:5000")
    app.run(host="0.0.0.0", port=10000)
