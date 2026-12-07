from app import app

client = app.test_client()
manifest = client.get('/manifest.json')
sw = client.get('/sw.js')
index = client.get('/')
html = index.get_data(as_text=True).lower()

print('manifest_status=', manifest.status_code)
print('manifest_mime=', manifest.mimetype)
print('sw_status=', sw.status_code)
print('sw_mime=', sw.mimetype)
print('index_status=', index.status_code)
print('has_manifest_link=', 'rel="manifest"' in html or 'href="./manifest.json"' in html)
print('has_pwa_script=', './static/js/pwa.js' in html)
