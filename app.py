import os
import sys
from flask import Flask, render_template, request
import copy

if getattr(sys, 'frozen', False):
    app = Flask(__name__, template_folder=os.path.join(sys._MEIPASS, 'templates'), static_folder=os.path.join(sys._MEIPASS, 'static'))
else:
    app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    list_1d = [10, 20, 30, 40, 50]
    list_2d = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]
    
    step1_1d = list(list_1d)
    step1_2d = copy.deepcopy(list_2d)
    
    acc_1d = list_1d[1]
    acc_2d = list_2d[1][1]
    
    list_1d.insert(3, "Data Structure")
    del list_2d[2][2]
    
    step3_1d = list(list_1d)
    step3_2d = copy.deepcopy(list_2d)
    
    idx_1d = list_1d.index("Data Structure")
    
    val_to_search = ""
    idx_2d = None
    search_error = None
    is_post = False
    
    if request.method == 'POST':
        is_post = True
        user_input = request.form.get('preferred_value', '').strip()
        if user_input:
            try:
                val_to_search = int(user_input)
            except ValueError:
                val_to_search = user_input
                
            try:
                idx_2d = list_2d[1].index(val_to_search)
            except ValueError:
                search_error = "Value not found in the second row."

    data = {
        'step1_1d': step1_1d,
        'step1_2d': step1_2d,
        'acc_1d': acc_1d,
        'acc_2d': acc_2d,
        'step3_1d': step3_1d,
        'step3_2d': step3_2d,
        'idx_1d': idx_1d,
        'val_to_search': val_to_search,
        'idx_2d': idx_2d,
        'search_error': search_error,
        'is_post': is_post
    }

    return render_template('index.html', data=data)

if __name__ == '__main__':
    app.run(port=5000)
