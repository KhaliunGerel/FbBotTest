from FacebookWebBot import *
bot = FacebookBot()

bot.set_page_load_timeout(1000)


bot.login("tumetume536@yahoo.com", "Serenity21")

postUrl = "https://www.facebook.com/WorldFoodProgramme/photos/a.59121880177/10156987030920178/?type=3&theater"
commentMSG = "Facebook Ca¥omment api "

bot.commentInPost(postUrl, commentMSG)

