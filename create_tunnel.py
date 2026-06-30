from pyngrok import ngrok

public_url = ngrok.connect(8000, bind_tls=True)
print(public_url.public_url)
print("Tunnel running. Press Ctrl+C to stop.")
input()
