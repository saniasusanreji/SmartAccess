from flask import Flask, render_template, request, jsonify
import qrcode, io, base64, random, threading, time, socket

app = Flask(__name__)

# ---------------- GLOBALS ----------------
AUTHORIZED_PHONE_IP = "192.168.220.126"  # replace with your phone IP
current_token = None
current_otp = None
otp_used = False
login_successful = False
last_heartbeat = time.time()

OTP_REFRESH_INTERVAL = 60  # seconds
SESSION_TIMEOUT = 10        # seconds inactivity before auto logout

lock = threading.Lock()

# ---------------- HELPERS ----------------
def get_laptop_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('1.1.1.1', 1))
        ip = s.getsockname()[0]
    except:
        ip = '127.0.0.1'
    finally:
        s.close()
    return ip

def generate_qr_and_otp():
    """Generate a new token, OTP, and QR code for laptop scanning"""
    global current_token, current_otp, otp_used
    with lock:
        current_token = str(random.randint(100000, 999999))
        current_otp = str(random.randint(1000, 9999))
        otp_used = False
    laptop_ip = get_laptop_ip()
    url = f"http://{laptop_ip}:5000/authenticate?token={current_token}"
    qr = qrcode.QRCode(box_size=10, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    qr_b64 = base64.b64encode(buffer.getvalue()).decode()
    return qr_b64, url

# ---------------- BACKGROUND THREADS ----------------
def refresh_qr_periodically():
    while True:
        time.sleep(OTP_REFRESH_INTERVAL)
        with lock:
            if not otp_used and not login_successful:
                generate_qr_and_otp()

def check_session_timeout():
    global login_successful
    while True:
        time.sleep(1)
        if login_successful and time.time() - last_heartbeat > SESSION_TIMEOUT:
            print("[TIMEOUT] Session expired due to inactivity. ")
            login_successful = False
            print("Session timed out. Logging out.")
        time.sleep(1)
threading.Thread(target=refresh_qr_periodically, daemon=True).start()
threading.Thread(target=check_session_timeout, daemon=True).start()

# ---------------- ROUTES ----------------
@app.route('/')
def index():
    """Laptop main page: shows QR + OTP input box"""
    qr_b64, url = generate_qr_and_otp()
    return render_template("index.html", qr_image=qr_b64, token=current_token)

@app.route('/authenticate')
def authenticate():
    """Phone scans QR: shows OTP"""
    ip = request.remote_addr
    if ip != AUTHORIZED_PHONE_IP:
        return "Unauthorized device."

    token = request.args.get('token')
    with lock:
        if token != current_token:
            return "Invalid or expired token."
    return render_template("login.html", otp=current_otp, token=current_token)

@app.route('/verify', methods=['POST'])
def verify():
    """Laptop submits OTP entered from phone"""
    global login_successful, last_heartbeat, otp_used
    token = request.form.get('token')
    otp_entered = request.form.get('otp')
    with lock:
        if token == current_token and otp_entered == current_otp:
            login_successful = True
            otp_used = True
            last_heartbeat = time.time()
            return render_template("welcome.html")
        else:
            return render_template("index.html", qr_image=generate_qr_and_otp()[0], token=current_token, error="Invalid OTP. Try again.")

@app.route('/status')
def status():
    return jsonify({'logged_in': login_successful})

@app.route('/heartbeat')
def heartbeat():
    global last_heartbeat
    if login_successful:
        last_heartbeat = time.time()
        print(f"[HEARTBEA] Recieved at {time.strftime('%H:%M:%S')}")
        return "OK", 200
    print("[HEARTBEAT] Rejected - Not logged in")
    return "Not logged in", 403
# ---------------- RUN SERVER ----------------
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)