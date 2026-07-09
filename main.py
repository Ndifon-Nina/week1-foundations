import json
#open the json file
file= open("post.json", "r")
posts= json.load(file)
file.close()

#check if there any post in the json file
if len(posts) == 0:
    print('No posts available')
else:
    #count total post
    total_post= len(posts)
    categories= {}
    #count categories
    for post in posts:
        category = post['category']
        if category in categories:
            categories[category]+=1
        else:
            categories[category]=1
    #find the category with the highest count number       
    top_category= max(categories, key=categories.get)
    #count total words
    total_words=0
    for post in posts:
        total_words= total_words + post['wordcount']
    #Average words per post
    average_words = total_words/total_post
    #find oldest post
    oldest_post= posts[0]['date']
    for post in posts:
        if post['date'] < oldest_post:
            oldest_post = post['date']
    
    #Ask user for a category
    print('\n Categories available:')
    for category in categories:
        print("-",category)
    
    user_choice= input('\nEnter a category to see the number of posts in that category: ')
    print('\nPosts in', user_choice,)
    found = False
    for post in posts:
        if post['category'] == user_choice:
            found = True
            print(post['title'])
    if found== False:
        print('No posts found in this category')
    

    
    # print summary of the posts

    print("\nSummary of the posts:")
    print("Total post:", total_post)
    print("Top category:", top_category)
    print("Average words:", average_words)
    print("Oldest post:", oldest_post )
