# Super Sync

Since fuzzing and scans were disallowed for this CTF, I start this challenge by having a look at the website by hand. We're met with this homepage:

![The homepage with links to several other pages](Images/SSHomepage.png)

The login page immediately grabs my attention, but since we have no login info, I hold off for the moment:

![Login page, nothing unusual](Images/SSLogin.png)

The news page is also linked a few times, so this is the next thing I look at:

![Many articles, only one is a real link: an infrastructure update](Images/SSCommunityNews.png)

Since the rest of them are not real links and provide nothing interesting, I take a look at the October Infrastructure Update page:

![It mentions support tools, and provides a path for one of them](Images/SSInfraUpdate.png)

This page mentions "request replay capabilities", which allows their support team to attach HTTP requests to support tickets. It also mentions that the console for this can be found at /support/relay. As it turns out, I am able to access this console without authenticating:

![There are four tickets listed](Images/SSSupportReplay.png)

After taking a look at all of these, the third ticket, #4418 seems the most promising, these screenshots contain the full page for this:

![The description of the issue regarding the dashboard not loading](Images/SSTicket.png)

![HTTP requests 1-2](Images/SSRequests1-2.png)

![Requests 3-4](Images/SSRequests3-4.png)

Request 3 gives us a username for /login, but no password.  
Given this, I try various SQL injection methods for authentication bypass, but all of them result in an invalid login:

![Invalid login](Images/SSInvalidLogin.png)

Since the username on its own is useless, I looked elsewhere, and in request 4 we are shown the session cookie provided as a header.  
Opening up burpsuite, I edit a HTTP request I intercepted for the dashboard page:

![The original request](Images/SSInitialRequest.png)

Becomes:

![The request with the cookie header added](Images/SSEditedRequest.png)

Forwarding this request logs me in as organizer_jane, and shows me this page:

![The organizer dashboard](Images/SSOrganizerDashboard.png)

Scrolling down to the bottom of the page, we get the flag:

![The flag](Images/SSFlag.png)