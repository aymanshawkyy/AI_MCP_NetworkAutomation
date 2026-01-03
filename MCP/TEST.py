import splunklib.client as client

# Connection details
HOST = "localhost"
PORT = 8089
USERNAME = "ayman"
PASSWORD = "P@ssw0rd"
SCHEME = "https"

print("🔌 Connecting to Splunk...")

try:
    service = client.connect(
        host=HOST,
        port=PORT,
        username=USERNAME,
        password=PASSWORD,
        scheme=SCHEME,
        verify=False  # Disable SSL verification if using self-signed cert
    )

    print("✅ Connected successfully!")

    print("\n📦 Installed Apps:")
    for app in service.apps:
        print(" -", app.name)

    print("\n📊 Indexes:")
    for index in service.indexes:
        print(" -", index.name)

except Exception as e:
    print("❌ Connection failed:", e)