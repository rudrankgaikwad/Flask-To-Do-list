from flask import Flask, render_template, request, redirect, url_for

app=Flask(__name__)
tasks=[]
task_id_counter=1

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['GET', 'POST'])
def add_task():
    global task_id_counter
    if request.method == 'POST':
        title = request.form.get("title","").strip()
        priority = request.form.get("priority","").strip()

        if not title or not priority:
            error = "Both title and priority are required."
            return render_template('add_task.html', error=error)
        if len(title) < 3:
            error = "Title must be at least 3 characters long."
            return render_template('add_task.html', error=error)

        new_task = {
            "id": task_id_counter,
            "title": title,
            "priority": priority,
            "done": False
        }
        tasks.append(new_task)
        task_id_counter += 1
        return render_template('result.html', task=new_task, message="Task added successfully !")
    return render_template('add_task.html')

@app.route('/toggle/<int:task_id>', methods=['POST'])
def toggle_task(task_id):
    for task in tasks:
        if task['id'] == task_id:
            task['done'] = not task['done']    
            break
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    global tasks
    tasks = [task for task in tasks if task['id'] != task_id]
    return redirect(url_for('index'))

@app.route('/about', methods=['GET'])
def about():
    return render_template('result.html', is_about=True)

if __name__ == '__main__':
    app.run(debug=True)
    