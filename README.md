                                          ABSTRACT

The SmartAccess project aims to improve login security by using a dual-device authentication system over a local network. The goal is to ensure that only an authorized user’s mobile device can authenticate and unlock access on a laptop or desktop connected to the same Wi-Fi or hotspot. The system uses Flask (Python) as the backend web framework to host the authentication server. When accessed, the laptop webpage generates a QR code and a time-sensitive OTP that is valid for 60 seconds. The authorized phone scans the QR code to display the OTP, which must be entered on the laptop to complete the login. The user’s mobile IP address is checked to prevent unauthorized devices on the same network from logging in. A session token is created after successful authentication to maintain the secure connection. A heartbeat mechanism verifies active connectivity periodically. If the user’s phone disconnects or moves out of range, which is about 10 meters, the session automatically ends, logging the user out. Key outcomes include better local network-based security, device-specific authentication, and real-time session monitoring. The project showcases a practical mix of web networking concepts, session management, and IP-based access control. It offers a lightweight but effective authentication framework without depending on external internet connectivity.


















							









                                                      INTRODUCTION

In today's world, we rely heavily on digital systems. Securing access to personal and institutional computers has become essential. Traditional methods like passwords and biometrics are vulnerable to shoulder surfing, data leaks, and device breaches. This project, *SmartAccess*, tackles these issues by introducing a network-aware, dual-device authentication system. It improves security and usability by ensuring that only a specific mobile device can unlock a computer. 

Unlike regular login systems that do not verify identities on a network level, SmartAccess uses local Wi-Fi or hotspot connections to pair a mobile phone with a PC securely. It features QR-based login with OTP verification, continuous presence monitoring through heartbeat signals, and automatic system locking when disconnected. The system limits access to a specific IP address and works entirely within a local network without needing internet access. It also incorporates technologies like Flask, IP validation, and session control. Currently, it supports only one authorized device within a 10-meter range and does not provide biometric or remote login options. However, its design sets the stage for future applications in IoT, smart homes, and secure workstations.










                                                
















                            
                         LITERATURE REVIEW


Related Work  
•	WhatsApp Web Authentication: Uses QR code scanning for session initiation but does not have continuous presence monitoring.  
•	Heartbeat Authentication in IoT: Systems like HeartPrint and Pulse-to-Pair use biometric or wireless signals to verify presence in healthcare and smart environments.  
•	Two-Factor Authentication (2FA): This method is widely used, but it requires internet access and manual input, which means it lacks real-time presence validation.  

Relevant Research and Technologies  
•	HeartPrint: Continuous Multiuser Authentication Using Wireless Sensing, IEEE, 2022.  
•	Pulse-to-Pair: Heartbeat-Based Authentication for IoT Devices, Springer, 2023.  
•	Patent US20220237269A1: Combines biometric and heartbeat patterns for secure access.  
•	Protocols: HTTP, IP filtering, session tokens, and LAN-based communication.
•	B. V. Lahari, B. Dhathri, G. Nithin and K. C.R., "Elevating Login Security with Hybrid Encryption Enhanced QR Authentication," 2024 9th International Conference on Communication and Electronics Systems (ICCES


























                               SYSTEM DESIGN/METHODOLOGY



The SmartAccess system offers a secure, password-free login experience by connecting a laptop to a mobile phone over a local network. The main idea is to allow access to the computer only when the trusted mobile device is nearby and linked to the same Wi-Fi or hotspot. This is done through QR code scanning, OTP verification, IP-based access control, and real-time session monitoring. The laptop runs a Flask-based Python web server that generates a unique token and OTP, encodes them into a QR code, and displays it on a local web page. The mobile phone scans the QR code and accesses the embedded URL, which includes the token. The server checks the incoming request's IP address to ensure it matches the authorized mobile device. If it does, the phone shows the OTP, which the user then enters on the laptop to finish the authentication. Once logged in, the system starts a heartbeat mechanism where the client sends regular HTTP GET requests to confirm its presence. If the server detects a lost connection or no heartbeat signals, it automatically locks the system and resets the login page.

The network setup includes two devices—the laptop and the mobile phone—communicating over a shared local network.

 +-------------------+           Wi-Fi / Hotspot        +-------------------+
|                             | <-----------------------------> |                             |
|   Laptop (Server) |                                          |  Mobile (Client)  |
|  - Flask Web App  |                                        | - QR Scanner App  |
|  - OTP Generator  |                                         | - OTP Display     |
|  - Session Control |                                         | - Heartbeat Sender |
+-------------------+                                           +-------------------+

         ↑                                                                           ↓
   QR Code Generation                                        IP-based Access Control
         ↑                                                                           ↓
   OTP Verification                                              Heartbeat Monitoring
         ↑                                                                           ↓
   Auto Lock Trigger                                           Disconnection Detection

 The laptop runs the Flask server and provides the authentication interface, while the mobile phone serves as the verification device. Communication uses HTTP protocols, specifically GET and POST requests, and depends on IP addressing for device-level access control. The system primarily uses Python, with Flask managing routing and sessions. The frontend components are created using HTML, CSS, and JavaScript. Key libraries include qrcode for generating QR codes, random for creating tokens and OTPs, and socket for IP detection. Wireshark is used to check network packets and confirm IP communication, while Kali Linux can be optionally used for penetration testing and security analysis. The system works entirely offline, using local IP addresses and subnet settings for secure communication without needing the internet.

Multiple algorithms and configurations support the system's functionality. Token and OTP generation use Python’s random functions to create session-specific credentials that expire every 60 seconds. The QR code contains a URL pointing to the laptop’s IP and includes the token for session identification. When scanned, the server captures the client’s IP using Flask’s request.remote_addr and compares it to the authorized IP. OTP verification matches the entered code against the stored value on the server. The heartbeat mechanism involves periodic GET requests from the client to a dedicated endpoint, with the server tracking timestamps to detect disconnection. If the heartbeat fails for a set interval, the session ends, and the system locks automatically. This ongoing monitoring ensures access is granted only when the authorized device is actively present, improving both usability and security through network-aware authentication.



































                                                  
                                                    IMPLEMENTATION

The SmartAccess project was implemented in a step-by-step process. It focused on secure device pairing, session control, and real-time network monitoring. The development used Python and Flask for the backend, with HTML, CSS, and JavaScript for the user interface. The system operates entirely within a local network. This setup allows a laptop and mobile phone to communicate securely without needing internet access.

The first step was to set up the Flask server on the laptop. The server was configured to run on 0.0.0.0 to make it available to other devices on the same network. A function was created to detect the laptop’s IP address using Python’s socket module. This IP is included in the QR code for device pairing.

 
 

Next, the QR code generation module was developed. A random token and OTP are created using Python’s random library and converted into a URL with the qrcode library. This URL is shown as a QR code on the laptop’s login page and refreshes every 60 seconds to keep the session fresh.

 
 

After the QR code is scanned by the mobile phone, the Flask server captures the phone’s IP address using request.remote_addr. If this IP matches the authorized device, the phone shows the OTP. Unauthorized devices see an “Access Denied” message.

 


The laptop interface has a field for entering the OTP. When the user types in the OTP, the server checks it against the stored value. If it matches, the session is authenticated and access is granted. If not, a new QR code is generated, and the login attempt is rejected.

 
 

To keep the authorized device connected, a heartbeat mechanism was added. The mobile phone sends regular GET requests to a /heartbeat endpoint. The server records the last received heartbeat timestamp and automatically locks the session if the phone disconnects or goes out of range.

 

Test Cases and Scenarios Considered
Several test cases were conducted to ensure the system's strength and reliability:
- Valid Device Login: An authorized phone scans the QR code, receives the OTP, and logs in successfully.
- Unauthorized Device Attempt: An unregistered phone scans the QR code and gets an access denied message.
- Incorrect OTP Entry: The authorized phone displays the OTP, but entering the wrong OTP on the laptop leads to a login failure.
- Session Timeout: The QR code expires after 60 seconds, prompting the generation of a new token and QR code.
- Heartbeat Loss: The authorized phone disconnects from the network, causing the session to lock within 10 seconds.
- Multiple Device Attempt: Only one device is allowed; if a second device tries to connect, it is denied access even if on the same network.

These scenarios show the system’s ability to enforce strict access control, maintain session integrity, and respond to network changes. The modular design also allows for future improvements like biometric integration, Bluetooth proximity sensing, and encrypted communication.














                                           RESULTS AND ANALYSIS

The SmartAccess system was successfully set up and tested on various devices connected to the same local network. It showed strong and dependable authentication without needing an internet connection. When the Flask server started, the laptop automatically found its local IP address, allowing easy access from the authorized mobile device. The QR code and OTP changed every 60 seconds, ensuring fresh sessions and reducing the chance of replay attacks. 

 
 
 
 
 

Network performance was tested under typical hotspot and Wi-Fi conditions. The average latency between the phone and laptop during QR scanning and OTP retrieval was below 100 ms, showing almost instant response times. Throughput stayed stable, as the system mostly exchanged small HTTP requests and minimal data. Packet loss was very low during regular use, and the heartbeat mechanism detected disconnections reliably within 3 to 5 seconds, causing automatic logout. This real-time monitoring confirmed the system's ability to keep session integrity and enforce presence-based access control.

Security was notably effective because of the two-layered approach: IP-based device validation and OTP verification. Unauthorized devices trying to scan the QR code were consistently blocked, and OTPs expired right after each cycle, preventing reuse. Compared to traditional password-based login systems, SmartAccess reduces the risk of brute-force attacks and phishing, providing a more secure and user-friendly option. Unlike biometric or cloud-based authentication methods, SmartAccess works entirely offline and can easily be customized to any device by just updating the authorized IP address in the code, making it very flexible for personal or institutional use.

Overall, the system met and surpassed expectations, delivering a fast, secure, and easy login experience. Its modular design and focus on basic networking principles showcase applied computer science concepts in real-world situations.







                                                               DISCUSSION

The successful implementation of SmartAccess shows that using a dual-device, IP-based authentication system within a local network is both feasible and effective. The results demonstrate that the system works reliably under usual conditions, providing fast response times, minimal delays, and secure session handling. The dynamic QR code and OTP mechanism, along with IP validation and heartbeat monitoring, created a strong level of security that prevented unauthorized access. The system’s ability to auto-logout when the authorized phone disconnects further supported its reliability and quick response.

During development, several challenges arose. Ensuring correct IP detection across different network setups, such as Wi-Fi and hotspots, needed careful management of socket connections and network interfaces. Handling session tokens and OTPs in memory required precise timing and cleanup to prevent stale data or false positives. Additionally, testing the heartbeat mechanism under various network conditions uncovered edge cases where delayed packets or temporary disconnections could disrupt session continuity. These issues were resolved by adjusting the heartbeat interval and timeout settings.

Looking ahead, there are many opportunities for improvement. Integrating Bluetooth or NFC could improve proximity detection without depending solely on IP addresses, making the system more adaptable in environments with changing IP addresses. Adding biometric verification on the phone before showing the OTP would provide an extra layer of user identity verification. Implementing TLS encryption would secure data exchange even within local networks, guarding against packet sniffing or man-in-the-middle attacks. Moreover, the system’s design allows for easy customization; by simply updating the authorized IP address in the code, it can be tailored for any device, making it suitable for broader use in homes, offices, or institutions.

SmartAccess not only meets its goals but also creates new opportunities for rethinking how to achieve secure, offline authentication using everyday devices and basic networking principles.















                           
                              CONCLUSION AND FUTURE WORK

The SmartAccess project showcases a secure, password-free authentication system that uses local network communication between a laptop and a mobile phone. By combining IP-based access control, dynamic QR code generation, OTP verification, and a heartbeat mechanism, the system ensures that only an authorized device can start and keep a login session. The implementation met all expected goals. It provided fast response times, reliable session management, and strong protection against unauthorized access. Its offline functionality and ability to customize for any device by updating the IP address make it a flexible solution for personal and institutional use.

In real-world cybersecurity and networking, SmartAccess offers a practical alternative to traditional password-based systems. It works well in settings where internet access is limited or not wanted, such as secure labs, remote field operations, or private networks. Its dependence on physical proximity and network presence makes it perfect for improving access control in shared workspaces, schools, and home networks. The system also serves as a teaching tool, highlighting important concepts in IP addressing, HTTP communication, and session security.

Looking ahead, several improvements could enhance the system’s features. Adding Bluetooth or NFC would allow proximity-based authentication without depending on IP addresses, increasing flexibility in changing network environments. Including biometric verification on the phone before displaying the OTP would add user-level identity confirmation, boosting security. Implementing TLS encryption would protect data exchange, even on local networks, while multi-user support could expand the system’s use in collaborative settings. These changes would not only improve the user experience but also increase SmartAccess’s potential as a scalable and secure authentication framework.











                                                            





                                     REFERENCES

•	Naser, Maysaa & Jasim, Eman & Al-Mashhadi, Haider. (2020). QR code based two-factor authentication to verify paper-based documents. TELKOMNIKA (Telecommunication Computing Electronics and Control). 18. 1834. 10.12928/telkomnika.v18i4.14339. 
•	B. V. Lahari, B. Dhathri, G. Nithin and K. C.R., "Elevating Login Security with Hybrid Encryption Enhanced QR Authentication," 2024 9th International Conference on Communication and Electronics Systems (ICCES), Coimbatore, India, 2024, pp. 786-791, doi: 10.1109/ICCES63552.2024.10860072.
•	Max E. Vizcarra Melgar and Luz M. Santander, “An alternative proposal of tracking products using digital signatures and QR codes,” in Proceedings of the 2014 IEEE Colombian Conference on Communications and Computing, June 2014.
•	https://www.ijert.org/research/mobile-based-anti-phishing-system-using-secure-qr-code-IJERTV4IS120289.pdf
•	https://ijarsct.co.in/Paper14204.pdf
•	Miss. Shweta Kamble, Miss. Pooja Kendre, Miss. Ayesha Siddiqua, Mr. Deshpande G. R. Gramin Technical and Management, Nanded, Maharashtra, India. DOI: 10.48175/IJARSCT-14204
•	QR CODE BASED SECURITY SYSTEM TO PREVENTUNAUTHORIZED ACCESS Kartheshwar by Kartheshwar S published on International Journal of Students’ Research In Technology & ManagementVol. 3(04), April 2015, ISSN 2321-2543, Pg. 336-339

