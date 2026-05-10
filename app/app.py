from flask import Flask, render_template_string
app = Flask(__name__)

HTML_PAGE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Anime World</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: Arial, sans-serif;
        }
        body {
            background: linear-gradient(to right, #141e30, #243b55);
            color: white;
            min-height: 100vh;
        }
        nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 20px 60px;
            background: rgba(0,0,0,0.3);
            backdrop-filter: blur(8px);
        }
        nav h1 { font-size: 32px; color: #ff4b91; }
        nav ul { display: flex; list-style: none; gap: 25px; }
        nav ul li a {
            text-decoration: none;
            color: white;
            font-size: 18px;
            transition: 0.3s;
        }
        nav ul li a:hover { color: #ff4b91; }
        .hero {
            display: flex;
            justify-content: center;
            align-items: center;
            gap: 50px;
            padding: 80px 60px;
            flex-wrap: wrap;
        }
        .hero-text { max-width: 500px; }
        .hero-text h2 { font-size: 52px; margin-bottom: 20px; }
        .hero-text span { color: #ff4b91; }
        .hero-text p {
            font-size: 18px;
            line-height: 1.6;
            margin-bottom: 30px;
            color: #ddd;
        }
        .btn {
            padding: 14px 28px;
            border: none;
            background: #ff4b91;
            color: white;
            font-size: 18px;
            border-radius: 10px;
            cursor: pointer;
            transition: 0.3s;
        }
        .btn:hover { background: #ff2d78; transform: scale(1.05); }
        .hero img {
            width: 380px;
            border-radius: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.5);
        }
        footer {
            text-align: center;
            padding: 20px;
            margin-top: 30px;
            color: #ccc;
        }
        @media(max-width: 768px) {
            .hero-text h2 { font-size: 40px; }
            nav { flex-direction: column; gap: 15px; }
        }
    </style>
</head>
<body>
    <nav>
        <h1>AnimeVerse</h1>
        <ul>
            <li><a href="#">Home</a></li>
            <li><a href="#">Gallery</a></li>
            <li><a href="#">Characters</a></li>
            <li><a href="#">Contact</a></li>
        </ul>
    </nav>
    <section class="hero">
        <div class="hero-text">
            <h2>Welcome to <span>Anime World</span></h2>
            <p>
                Explore stunning anime art, legendary characters, and immersive stories.
                This Flask-powered anime website is designed with a modern UI and vibrant visuals.
            </p>
            <button class="btn">Explore Now</button>
        </div>
        <img src="https://images.unsplash.com/photo-1578632767115-351597cf2477?q=80&w=1200&auto=format&fit=crop" alt="Anime Girl">
    </section>
    <footer>
        <p>Made with Flask ❤️ | AnimeVerse</p>
    </footer>
</body>
</html>
'''

@app.route('/')
def home():
    return render_template_string(HTML_PAGE)

@app.route('/health')
def health():
    return {"status": "healthy"}, 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
