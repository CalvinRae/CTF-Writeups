# Roast of The Month

Since fuzzing and scans were disallowed for this CTF, I start this challenge by having a look at the website by hand. We're met with this homepage:

![The website's homepage, which has links to a recipes page and a community uploads page](Images/RoTMHomepage.png)

After this, I looked at the links, first Recipes:

![The Recipes page links to two other pages, Ethiopian Sunrise and Colombian Reserve](Images/RoTMRecipes.png)

Both of the following pages have similar content, here's Ethiopian Sunrise, notice in particular the URL:

![Lists an author, the review's content, and the review ID 2041, which is a link](Images/RoTMEthiopianSunrise.png)

Finally, we reach the end of this chain of links with review 2041:

![It provides a UUID](Images/RoTMReview2041.png)

Notice the UUID here matches the one in the URL from earlier.  
Now that I've seen all of the Recipes content, I move on to Community Uploads:

![It lists a review ID as well, which is again a link](Images/RoTMCommunityUploads.png)

The content of the page for review 7714 is as follows:

![It gives us another UUID](Images/RoTMReview7714.png)

Since I have another UUID now, I try placing it into the URL where the previous one was, which gets us the flag:

![This gets us the flag](Images/RoTMFlag.png)