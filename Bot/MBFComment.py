from FacebookWebBot import *
bot = FacebookBot()

bot.set_page_load_timeout(1000)


bot.login("tumetume536@yahoo.com", "{pass:Serenity}")

postUrl = "https://www.facebook.com/WorldFoodProgramme/photos/a.59121880177/10156987030920178"
commentMSG = "Facebook Comment api "

bot.commentInPost(postUrl, commentMSG)

