def encode(color, all_colors):
    # color: one of all_colors, e.g. "green"
    # all_colors: every color there is, e.g. ["red", "green", "blue"]
    # return a list of numbers for this color
    result = [0] * len(all_colors)
    result[all_colors.index(color)] = 1
    return result
