import os, logging
from pymongo import MongoClient
import dns.resolver, certifi

# 1) Force public DNS (bypass flaky resolv.conf)
resolver = dns.resolver.Resolver(configure=False)
resolver.nameservers = ["8.8.8.8", "1.1.1.1"]
dns.resolver.default_resolver = resolver

# 2) Show SRV & TXT records (should list 3 hosts + options)
try:
    srv = dns.resolver.resolve("_mongodb._tcp.cluster0.bzqyrad.mongodb.net", "SRV")
    txt = dns.resolver.resolve("_mongodb._tcp.cluster0.bzqyrad.mongodb.net", "TXT")
    print("SRV:", [f"{r.target}:{r.port}" for r in srv])
    print("TXT:", [t.to_text() for t in txt])
except Exception as e:
    print("DNS check failed:", e)

# 3) Enable PyMongo server selection debug (prints why it can’t find primary)
logging.basicConfig(level=logging.DEBUG)

uri = "mongodb+srv://stavos114_db_user:miZi73XSS11P2mHr@cluster0.bzqyrad.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
try:
    client = MongoClient(uri, tlsCAFile=certifi.where(), serverSelectionTimeoutMS=20000)
    print(client.admin.command("ping"))  # expect {'ok': 1.0}
except Exception as e:
    print("CONNECT ERROR:", repr(e))


