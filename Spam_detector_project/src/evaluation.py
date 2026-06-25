def accuracy(y_true : list , y_pred : list):
    count = 0 
    for i in range(len(y_pred)) :
        if y_pred[i] == y_true[i] :
            count +=1

    return count / len(y_pred) *100

def confusion_matrix(y_true, y_pred):
    pass