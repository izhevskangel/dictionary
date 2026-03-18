def change_coords(x1, y1, x2, y2, dic):
    dic["coords"]=[[x1,y1],[x2,y2]]
    dic["width"] = abs(x2-x1)
    dic["height"] = abs(y2-y1)
    return dic
#
# fig =  [
#     {"width": 7, "height": 6, "color": "blue", "coords": [[0,6][7, 0]]},
#     {"width": 10, "height": 5, "color": "blue", "coords": [[0,5],[10,0]]},
# ]

rectangle = {"width": 10, "height": 5, "color": "blue",
             "coords": [[0,5],[10,0]]}

rectangle = change_coords(1,7,4,4, rectangle)
print(rectangle)
