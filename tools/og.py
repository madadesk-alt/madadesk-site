"""Image de partage (Open Graph) : écrit og-image.png à la racine et l'ajoute aux pages.
Lancé par analytics.py, après toutes les pages.
- Remplace l'ancienne adresse og-image.jpg (jamais créée) par og-image.png.
- Ajoute og:image et la carte large Twitter/X aux pages qui n'en ont pas (blog FR et EN).
L'image (1200 x 630, PNG 16 couleurs) est encodée ci-dessous en base64."""
import base64, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
URL = "https://madadesk.agency/og-image.png"
PNG = """
iVBORw0KGgoAAAANSUhEUgAABLAAAAJ2BAMAAAC9bmZvAAAAMFBMVEX////s7/HQ1t3G1uTCztqvvcossbyOn69xiJwpo7E1f5JC
XXccYHggRmIWOFcTNFND5MtZAAAumklEQVR42u2deZRU5Z33P7equlsm804um5pklmITnMm8p7AbEk+WKaBZTDIJiyJMOLEVlUkm
k0ECxAUjRjANtNpJJseoaDqZzEiMaCevxmZpqDNn3jFBkBqzKAJa885EUUDLOUmE7lreP+6tqntv3VqaXun+fs5Ruu/yPPfe59O/
Z7nLY2QRou8J6BIIiSUklpBYQkgsIbGExBJCYgmJJSSWEBJLSCwhsYSQWEJiCYklhMQSEktILCEklpBYQmIJIbGExBISSwiJJSSW
kFhCSCwhsYTEEkJiCYklJJYQEktILCGxhJBYQmIJiSWExBISS0gsISSWkFhCYgkhsYTEEhJLCIklJJaQWEJILCGxhMQSQmIJiSUk
lhASS0gsIbGEkFhCYgmJJYTEEhJLSCwhJJaQWEJiCSGxhMQSEksIiSUklpBYQkgsIbGExBJCYgmJJSSWEBJLSCwhsYSQWEJiCYkl
JJYQEktILCGxhJBYQmIJiSWExBISS0gsISSWkFhCYgkhsYTEEhJLCIklJJaQWEJILCGxhMQSQmIJiSUklhASS0gsIbGEkFhCYgmJ
JYTEEhJLSCwhJJaQWEJiCSGxhMQSEksIiSUklpBYQkgsIbGExBJCYgmJJSSWEBJLSCwhsYSQWEJiCYklhMQSEktILCEklpBYQmIJ
IbGExBISSwiJJSSWkFhCSCwhsYTEEkJiCYklJJYQEktILCGxhLAJ9Ukq764eiGN9QMV1/mBke5/GqgE72lGtKrERI9aqAT1eqTVC
2ljvDqxXA56fGByxBqZxNYgRUgxKVTg4hazqcLhHrEEKHoMQJsVAivXuYB30uyq34SzWIAYOtbOGsViDWiHJrOEr1uA2dNTMGq5i
DXI7R82sYSrWoPfMVBkOT7EGvypSZTgcxRoCNZEqw+Eo1lAIFwpZw0+sIREtFLKGn1hDI1goZA03sYZIrFDIGm5iDZVQoZA1vMQa
MpFCIWt4iTV0AoVCll7/EhLr/KmAVBcOJ7GGUv2junD4iDWkooRCltpYQmKdR7WP6kJFLCGxzp9WjRpZw0WsoVb3qC5kGH/GSADM
iuV/fG/y3JLo+nv69KtNjge4L28a0hFryFU9qgvVeBcSS4iBFWvotZXVelfEEhLr/Gkqq/WuiCUklhADKdZQbCmr9a6IJSSWEBJL
nOdiDcmuvcYbFLGExBICvUzRf2Q7D2WTo5kxuxdpnDoUf9swg1eGJdaw5sj2na+Ontm41rnk4bdHz5y3pliJLdvtF24C61f5eJHd
/eD+5NjrV5VRJrtr637rp3VTb1zjs8HpVw4fCk5vmF7+oE+/cphD9YydcJnv6uNvvZpMx+sZPWmiyXk3EebQnA6i0sSY7+SvdE0X
kPn6Buu3ac/YOmQ3fdX64ZNPeZz4+m3OZsNtX/MmnVp/n5Xw7mip17/e+Nt2xw5TO4oUPLo3DsD8xWVe/8o83pn7scFHweOH8qsJ
zpljlnv9683bHXHl22pj9VnVtsn2ipcut4o/e5ftFU9/0LVp5su3uX69a4XXq7mWV3TPS5TI7qVp7a5geUnMs8HLLZZX7HqyTLh6
oCDOwe884T2lA1sLq0nvvvVwufPf6fhlrhrvfcb/uSP/44mPAvBUYcmvNjqLYO19nn3/+XPuMlqXt6T7o/65nbjc8+qqV8GT9+R/
3FNKTk7eGnf+usttVva5h92bp4vUc/4xOJIKRiVWX3HmM45ffh0Dzn7aseRuhwdP3Ve09w9cte4vHb+9FvMtxcuLXonuvtwlxeMO
H/aVilcbPAt2uUKS16ti9Zw4MmSGKbH6iuWuYl0B3Owq9sJoq0u43A7rHaKkPu5c8zm/3Db7BKETpzjbWM5QdNA/ZGUeK1r0kGPL
kw/77LMrXuL8044/gOAiJFZfBSxXi4fXEpxxN/1/mP+p2W//7n9wxDtXNPqNz+cazm70S+PRpGMsw1Xo+32P+efFkqTvcTTrfXd6
sES9emBgAtaIE2uLJwJtZJfHhURZKXi0UKKfcccVn76pr5vOqHjS7cxB383bfBZ25Xc85h+bStSrGUdiwVlIrD4i5S39H2aailSz
6PBPoTufwhlPTGgpzs3fTUdU7PTskKjQKCrwsG/Mc8Y535B1zPFzQ1hi9RVnvfVV15mkfzl6hctzb74T502qaNNflzqKhE+DB4B4
+UaRT8jqLtWYCpq+txEcv8xGYvUVe4uqhm1FYcaOR6W+cHUiV0Ze84qL+I4SSeSjYtq7prN8o8iJ3TE8VOpUQ35iOave2rDEov+e
sCmqrbr841HBHzuCdBWZ512Qaq/U5T9U+YizpSKS1R7LtpXa8Tq/hU5xVyKx+qyJlaiiJC1xSt8mssV6s3K9W/o4Std85cYzfVak
SgasSIWxhtqIxOozqroxahVYrOR6O0Y80vN61xsV01WIdbD8cb5dam1DpbGGlXq6YYApHwngVLXRJlYmKkYBMtUejS+HmoDjjgXz
LhudefV4Z+mhhHRbhYimiNWfJAG6C78b2155ydnOtVrcmfaKCTm2uLjz9NeKdTlV+WBcQS3YOMd7HI66vXbJBHNM/dK1EYCgX8v8
+IDcfh6xEWviW55WtjHhlaJCdyy5fS383w94xep2XcUtTT/7ZFGHs1DodS+abHi+3SuWq8U377I/2l0c45z9xplLTKYXRsvSibCr
w1Bv/TNl4oNxmFNhrCG0EEWsvj3he4+fdF/Umn3HTxR1zR1SC7Z/g/fc4S1rZ4kb29aM+cSPi8Qq/HizCcY3KSdW7ZIJY6+OlAsy
wTkmTIlWrCWDN0YILqww1tCgZ977mBU3EXrUtWRrlIvavFVhoQwuBDBavT0AZyPsD1YDnygdbIwmgPcVjUwkPW3pQJQyQxihMLhC
UdIt13N5s67096ZzYG4/j0yxQt8A6pwBqm41MN+73e3PLHaNBxXFklcdP68FCHnHyOqOrgs7hyKD5YaorLb05HJtd2ugfGxhwfOe
8YeHcxFwfNNlZQbgoH9vP49MserMfASxuci3qRlYsPPk1xcBWFFkjDdiOaoxO7kmbxqTt77Ssc7Mp26EPYEoU9TWDZVzL+ItsKxH
+ANbd9qufThSfuCiX28/j0yxrqQgi8W1vtEEGHfzEye/Pouw/3WKe+sophQnYczf+lbHWtPeOVzmuKySNqKlB97sfp5jk6LRivTu
B76w8zBgVBhr6NfbzyNTrEhREUe90cTl1r6j4TKDEnaRu/4pcmvb6Z/4J+EUI+zvnkMsA79NzCK3vvPQ85QZlO3/288jc7ihuLdU
4Y/XavZk95buNpYXq9AmPxUrk43p70mmXAjI+h/9wYMNc8M9GWmVWL3HjkxmyZJwosxeqZYHEmXKqZJYAOzafW+5G0wlxHJs0uX7
7p3vn8XBwzeWH1ePqyrsa7GKys+ouM+RdeNvSZSrCkfbKZXuaWWaZy+4t1weuYenxvb0hMb5Lk0/lCi7V6ciVr//HVX4y8rsfvDJ
Sonm89LML1yM89tbH3l3eB1mm57tNVpBz2y3mgVsbqcbYJ6YTkbr2bj+/s3XrUtb05NyqdVsSzsmp1cmrIZfsk+9nNsv5U73+rxI
bjN8Hc/8mH/6thv9tv0ss7b7Tr0rZdWdzcXGG1PjU3d9nd+3/gAnzHurFqo0+/7zsr12xVv9pv/56Z5mQYM3bDT9jTb7bhKpN6Xp
7e+/s9ZaYkyLRbaN30XOzeOm33/+v5i4++/aXKP6z+i/9qr7y+zU/++Rp78/H38+PXyfbMN//zn/23//f6ESPrN37kXHvfhvMzSQ
PXMg9gaJSu3kZKqz0X/+Vgnu/y/W5Ur/YdAH9bb8+tq1uLc7+i9v9u/+5Rv87/d/0nOe4N8/88H3tjm+V/z//l+3y1/9/b7lff/q
n///f+9//P/9///3vf//z//4//9/w/+//+f/+///+/+v/+ev//j/+r//r///z+/3//z///3/+///8v/8v/+e/0P/+n//v/+8/1Xn
7//OS1///f/4f4+r//+z///////////f/f7///9///////+/qf///f/hP6n/+/z5/+D/O/6//8J/m/K/7/8X+L+/+L/P/v//P+v
L/Tf/n//m//v//e/v/t/i//9n//+f//+//P/9/v/2P/v//v/9///v/zv/r+5/o///8f+Z+P+///9z6//f/9/7l/r//f/9f//f
/39z/X+//+//v/q/7P/v//v///v/X//f//f//f//f//f+1//3//3//7f//f//d//79//9f///P/9//9/9/+/8f/X//3/73//v/
3/+P/z/3f/9//3/3v/9//3/3/ff//7//3/3v/9//+/9/n/+f/9/3/+//3//f//f//v/7v/f/9/3/5f+//9//f//7v/3v//+f/1/
3n//3/8/9//3/2f//7/7v/f/9//3//v//+v/7f/3//+//7//v/v/+//+v/+//7//v/7//+///f/3//v/f/5//f//f//f//f//f/
/v/f//f/9//v/f//v/f//7/7/3P/+/f//+/9z//f//f//f//f//f/e/9z//f//f//f//f//f//f/97//v/f//fzX//f//f//f//
3/7/+//3/3f//f/+////f//d//v//f///+//3//f//v///7//f/9/4H/+P///+P//f/1/1H//3//e//n//f/4//j//z/9f///3/
8P/x//r/+P///9///+//f//f//f//f//f//f//f//f//f//f//f//f//f//f//f//f//f//f//f//f//f//f//f//f//f//f//f
eA==
"""
data = base64.b64decode("".join(PNG.split()))
out = root / "og-image.png"
if not out.exists() or out.read_bytes() != data:
    out.write_bytes(data)

TAGS = (f'<meta property="og:image" content="{URL}">\n'
        '<meta property="og:image:width" content="1200">\n'
        '<meta property="og:image:height" content="630">\n'
        '<meta name="twitter:card" content="summary_large_image">\n')
n = 0
for p in sorted(root.rglob("*.html")):
    if "tools" in p.parts or p.name.startswith("google"):
        continue
    s = p.read_text(encoding="utf-8")
    t = s.replace("https://madadesk.agency/og-image.jpg", URL)
    if 'property="og:image"' not in t and 'property="og:description"' in t:
        i = t.index('property="og:description"')
        j = t.index(">", i) + 1
        if t[j:j+1] == "\n":
            j += 1
        t = t[:j] + TAGS + t[j:]
    if t != s:
        p.write_text(t, encoding="utf-8")
        n += 1
print("og:", n, "page(s) mise(s) à jour")
