import urllib.request
import urllib.error

url = 'http://localhost:3001/admin/config'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as response:
        html = response.read().decode('utf-8')
        print("SUCCESS! HTML starts with:")
        print(html[:600])
        print("\nChecking if settings.peakHourStart appears in HTML...")
        if "settings.peakHourStart" in html:
            print("❌ ERROR: settings.peakHourStart is still in HTML literally!")
        else:
            print("✓ SUCCESS: settings.peakHourStart is NOT in HTML literally.")
except urllib.error.HTTPError as e:
    print(f"HTTP Error {e.code}: {e.reason}")
    print(e.read().decode('utf-8'))
except Exception as e:
    print(f"Error: {e}")
