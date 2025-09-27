from flask import Flask, render_template, request
from ai4bharat.transliteration import XlitEngine

app = Flask(__name__)

# Initialize the XlitEngine for all supported languages
# This might take some time and memory, so it's done once at startup.
e = XlitEngine(src_script_type="indic", beam_width=10, rescore=False)

@app.route('/')
def index():
    return render_template('index.html', languages=e.all_supported_langs)

@app.route('/transliterate', methods=['POST'])
def transliterate():
    text = request.form['text']
    lang = request.form['language']

    # Transliterate the input text to the selected language
    if lang == 'all':
        out = e.translit_sentence(text)
    else:
        out = e.translit_sentence(text, lang_code=lang)

    return render_template('index.html', languages=e.all_supported_langs, original_text=text, transliterated_text=out)

if __name__ == '__main__':
    app.run(debug=True)