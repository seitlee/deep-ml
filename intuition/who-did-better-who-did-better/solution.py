def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above
    m = sum(class_scores)/len(class_scores)
    sd = (sum((x-m)**2 for x in class_scores) / len(class_scores))**0.5
    return (score - m) / sd
