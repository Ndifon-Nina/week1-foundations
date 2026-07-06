import json
file= open("post json", "r")
posts= json.load(file)
file.close
total_post= len(posts)
categories= {}

for post in posts:
    category = post['category']
    if category in categories:
        categories[category]+=1
    else:
        categories[category]=1
top_category= max(categories, key=categories.get)

total_words=0
for post in posts:
    total_words= total_words + post['wordcount']
average_words = total_words/total_post
oldest_post= posts[0]['date']
for post in posts:
    if post['date'] < oldest_post:
        oldest_post = post['date']


print("\nResult")
print("Total post:", total_post)
print(" Top category:", top_category)
print("Average words:", average_words)
print("Oldest post:", oldest_post )