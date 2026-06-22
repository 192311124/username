Python
Run
from flask import Flask
app = Flask(__name__)
@app.route(&quot;/&quot;)
def home():
return &quot;GitHub Actions CI/CD Pipeline&quot;
if __name__ == &quot;__main__&quot;:
app.run(host=&quot;0.0.0.0&quot;, port=5000)