import matplotlib.pyplot as plt

def plot_subject_averages(df):
    subjects = ['Programming', 'Database', 'Networking', 'WebDev', 'AI']
    avgs = df[subjects].mean()
    
    fig, ax = plt.subplots()
    ax.bar(subjects, avgs, color='skyblue')
    ax.set_title("Average Marks per Subject")
    return fig

def plot_student_performance(student_row):
    subjects = ['Programming', 'Database', 'Networking', 'WebDev', 'AI']
    marks = student_row[subjects].values.flatten()
    
    fig, ax = plt.subplots()
    ax.plot(subjects, marks, marker='o', color='orange')
    ax.set_title(f"Performance for {student_row['Name'].values[0]}")
    return fig