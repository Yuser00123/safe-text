from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/encrypter')
def encryption_page():
    return render_template('encrypt.html', hide_or_show='hide')

@app.route('/decrypter')
def decryption_page():
    return render_template('decrypt.html', hide_or_show='hide')

def insert_word(word_list, key):
    result = []
    for word in word_list:
        result.append(key)
        result.append(word)
    return result


@app.route('/encrypt', methods=['POST'])
def encrypt():
    text = request.form['enc-text'].strip()
    key = request.form['enc-key'].strip()
    if len(key.split()) == 1:
        words_list = text.split()
        new_list = insert_word(words_list, key)
        good_list = insert_word(new_list, ' ')
        char_list = []
        for i in good_list:
            for j in i:
                char_list.append(j)
        char_code = []
        for i in char_list:
            if i != ' ':
                char_code.append(str(ord(i)))
            else:
                char_code.append(' ')
        final_text = '-'.join(char_code)
        return render_template('encrypt.html', hide_or_show='show', encrypted_text=final_text)
    else:
        return render_template('invalid.html', heading='INVALID KEY', text='The encryption key you are trying to use is invalid as it has more than one word, please provide a single word key to encrypt the text.', which_page='encryption_page')
@app.route('/decrypt', methods=['POST'])
def decrypt():
    text = request.form['dec-text'].strip()
    key = request.form['dec-key'].strip()
    splitted_text = text.split('-')
    new_text = []
    for i in splitted_text:
        if i != ' ' and i != '':
            new_text.append(chr(int(i)))
        else:
            new_text.append(' ')
    good_text = ''.join(new_text)
    better_text = good_text.split()
    if better_text[0] == key:

        best_text = []

        for j in better_text:
            if j != key:
                best_text.append(j)
    
        final_text = ' '.join(best_text)
        return render_template('decrypt.html', hide_or_show='show', decrypted_text=final_text)
    else:
        return render_template('invalid.html', heading='INVALID KEY', text='The key you provided is not the correct key which was used to encrypt this text, please provide the correct one.', which_page='decryption_page')

@app.route('/usage')
def usage_instructions():
    return render_template('how_to_use.html')

if __name__ == '__main__':
    app.run(debug=True)