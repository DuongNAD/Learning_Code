# Session 2 Opening - Transcript

- Video URL: https://www.youtube.com/watch?v=y54NnSpD4tg
- Language: en

---

**[00:30]** [music]

**[00:36]** Heat. Heat.

**[00:56]** [music]

**[01:00]** >> [music]

**[01:10]** [music]

**[01:32]** >> Hakiaki, it's time for the GC World

**[01:34]** session 2. Can you do a quick recap?

**[01:37]** >> Oh, it's is it that time already? Good

**[01:40]** [clears throat] morning, good evening,

**[01:42]** uh, good afternoon, wherever you are in

**[01:43]** the world. Welcome back to GCI World.

**[01:46]** I'm Mati, one of your instructors. So,

**[01:48]** session one in one minute. Here we go.

**[01:50]** So, last week we asked one big question.

**[01:52]** Why study data science? Here's the key

**[01:55]** idea. More data doesn't guarantee better

**[01:57]** knowledge. Remember that food truck

**[01:59]** example that we used in the lecture? Um,

**[02:01]** if it sold out all the sandwiches by

**[02:02]** noon, then we it may have missed

**[02:04]** customers. If the last one sold just

**[02:06]** before closing, then the number was just

**[02:08]** about right. So, same number, different

**[02:10]** decision. Data matters when it leads to

**[02:13]** action. So, how do we get from data to

**[02:16]** action? We use the same loop science

**[02:18]** uses. Hypothesize, experiment, analyze,

**[02:21]** revise. I think this is quite important

**[02:23]** because regardless of your major or

**[02:25]** level of understanding, this is

**[02:27]** something that you can use from day one.

**[02:29]** Three keys make it work.

**[02:30]** Hypothesis-driven objectives, actionable

**[02:33]** insights, and methods [music]

**[02:34]** comparison. And AI is going to is going

**[02:36]** to speed up the loop with the importance

**[02:38]** of you asking the right question getting

**[02:40]** more and more important. Then I went

**[02:43]** through the course logistics. I

**[02:45]** explained about the the tools you will

**[02:46]** use throughout throughout the course,

**[02:48]** how to complete this this course and

**[02:50]** also about the assignments. And I hope

**[02:52]** everyone is all clear by now. Has

**[02:54]** everyone completed the checklist and

**[02:56]** also submitted the attendance survey? If

**[02:58]** you haven't, the attendance survey

**[02:59]** closes at October 8th, 11:00 a.m. UTC

**[03:02]** and there's no late submissions, so make

**[03:04]** sure to submit um as soon as possible.

**[03:07]** Now, session two. Today's lectures is

**[03:10]** Shun, one of our TAs of the GCI World

**[03:12]** team. Perhaps some of you remember from

**[03:14]** the information session or orientation

**[03:16]** in August. He also has regular office

**[03:18]** hours on Fridays, 8:00 a.m. UTC. So make

**[03:21]** sure to check the calendar as well. And

**[03:23]** the topic of today is efficient data

**[03:25]** manipulation using NumPy. Why does this

**[03:28]** matter? So let's go back to the food

**[03:30]** truck example again. If it's one truck,

**[03:32]** then the analysis is very simple. Now

**[03:34]** imagine food trucks are running around

**[03:36]** the town recording every sale minuteby

**[03:38]** minute for a whole year. Then the

**[03:40]** numbers is like millions of data, right?

**[03:43]** and just writing a plain Python loop is

**[03:45]** going to take forever to run and also

**[03:47]** it's going to take forever to to for you

**[03:49]** to code as well. Num five which is short

**[03:52]** for numerical Python. It stores numbers

**[03:54]** in arrays and this allows you to write

**[03:56]** the code quicker and also the code takes

**[03:59]** less time to run and when your [music]

**[04:01]** analysis runs faster you can go around

**[04:03]** that hypothesized then test anal test

**[04:05]** loop much more faster. Sh will guide you

**[04:07]** through numpy using lecture videos with

**[04:09]** interactive hands-on exercises in

**[04:11]** between. Don't worry, the exercises is

**[04:13]** going to use Google Collab right in your

**[04:15]** browser. So, no need to install

**[04:17]** anything. We'll also take questions in

**[04:19]** between. So, make sure to ask question

**[04:20]** if you have. We also have the homework

**[04:23]** from this week. So, if you if you want

**[04:25]** to know how to do the homework, make

**[04:26]** sure to listen until the end. Right. So

**[04:28]** Shin over to you.

**[04:42]** Hi everyone. Um, welcome back to the ZCI

**[04:46]** world. So today is session two. I'm

**[04:49]** really glad that we have around

**[04:54]** 5.6,000

**[04:56]** people. Um yeah so my name is Hun

**[04:59]** Takazawa and as Zaki introduced me I am

**[05:03]** today's instructor and yeah so

**[05:09]** let's get on to the lecture. Um before

**[05:12]** we get into the

**[05:15]** lecture about numpai um I'm going I'm

**[05:18]** going to do a few announcements

**[05:22]** and this is a recap from um last session

**[05:25]** which was session one and here are the

**[05:30]** course tools we using for this course.

**[05:32]** Um so please bookmark these since we

**[05:38]** using um so many times since moment

**[05:42]** campus is for um submitting your all the

**[05:46]** assignments and slack is all the

**[05:49]** announcements is going to be posted and

**[05:52]** student guide and Google drive and so

**[05:55]** on. Yeah.

**[05:57]** So please bookmark it.

**[06:01]** And um in this like community we

**[06:07]** are um seeing quite lots of um post that

**[06:12]** says um let's join the WhatsApp WhatsApp

**[06:18]** um group. Um so we just um please just

**[06:22]** note that we do not have an official

**[06:25]** WhatsApp group and any WhatsApp um group

**[06:30]** seen suck is not our official group.

**[06:35]** Therefore we are not responsible for any

**[06:38]** problems that occurs outside of our

**[06:40]** community. So yeah which is like

**[06:44]** WhatsApp groups. So yeah please be

**[06:47]** careful about it.

**[06:50]** And please change your slack display

**[06:52]** name. Um please make sure to your Slack

**[06:56]** name Slack display name matches to your

**[07:00]** Omen campus account name. Um since we

**[07:05]** cannot um

**[07:07]** pick whether if it's you or not. Um if

**[07:11]** your name doesn't match, you may

**[07:14]** actually lose your results. So um please

**[07:20]** change it.

**[07:24]** Move on.

**[07:26]** And the office hours we are hosting um

**[07:31]** office hours which are aimed

**[07:36]** to help and ask any questions regarding

**[07:41]** the courses or

**[07:44]** etc. And yeah, we are hosting

**[07:50]** from sorry this is not next week.

**[07:55]** Yeah.

**[07:57]** And this is not mandatory just so just

**[08:00]** if you if you have any questions or have

**[08:03]** any if you want any help from our TAs

**[08:07]** you can join anytime. And so yeah

**[08:12]** also um there is an office hours by past

**[08:16]** outstanding student and I believe that

**[08:22]** there are already by few office hours by

**[08:28]** outstanding students. So um the

**[08:34]** in the student guide um you can check

**[08:40]** the schedule for his hours and the

**[08:43]** lecture too. So um please keep your eye

**[08:48]** in it.

**[08:50]** And one more things that um we have

**[08:54]** uploaded a our TA's self- introduction

**[08:59]** slides in the

**[09:02]** oops

**[09:04]** Google drive and this student guide.

**[09:09]** So

**[09:11]** if you are curious about who we are and

**[09:16]** we brought some comments. So yeah,

**[09:21]** please check it out.

**[09:24]** Let's go back to the slides.

**[09:29]** So um what we've learned what we've

**[09:32]** covered last session session one was um

**[09:38]** starting with uh what is muscle labs and

**[09:43]** what we doing what our program is and we

**[09:47]** had message from professor Matso to

**[09:51]** your um to to everyone and we watched a

**[09:56]** lecture video why we learned data

**[09:59]** science and

**[10:01]** course logistics and so on. So if you

**[10:04]** haven't watched the recordings or or if

**[10:09]** you haven't submitted your attendance

**[10:11]** survey, I recommend you to do so.

**[10:15]** So let's kick off today's session. Um

**[10:19]** again my name is Shun Takazawa and I am

**[10:22]** a student in New Zealand living living

**[10:25]** in New Zealand and I joined Matsol lab

**[10:27]** in the end of 2024 and I also um took

**[10:32]** the GCI course in Japan

**[10:35]** nearly 2024 and got a certification like

**[10:40]** this which is in a Japanese version but

**[10:43]** yeah and my hobby is playing cello And

**[10:48]** yeah,

**[10:52]** so today's lecture is about efficient

**[10:55]** data manipulation using numpy

**[10:58]** and our schedule is

**[11:02]** done in here. But um yeah, so next we

**[11:06]** are going to watch a lecture video. But

**[11:09]** um I'm planning to

**[11:13]** be coming back in every like 5 minutes

**[11:16]** to do a quick hands-on exercise. So um

**[11:21]** please stay tuned and stay m from your

**[11:25]** desk.

**[11:26]** So yeah,

**[11:29]** this is the course road maps and we are

**[11:33]** in the second.

**[11:39]** Yeah. So um today's overview is firstly

**[11:43]** what is numpy and what is a python

**[11:48]** library and what is numpy going to cover

**[11:51]** and numpy functions such as data

**[11:54]** manipulation using 1D arrays and 2D

**[11:57]** arrays. So there is keywords universal

**[12:02]** function broadcasting indexing slicing

**[12:06]** access

**[12:08]** and so on.

**[12:10]** So um today's materials

**[12:14]** is in the Google drive.

**[12:20]** You can

**[12:22]** go to the number three

**[12:25]** picture materials

**[12:29]** session two.

**[12:33]** Yeah. And please

**[12:36]** I recommend you to open the notebook.

**[12:40]** The second one

**[12:44]** we will be using this notebook for the

**[12:47]** exercise. So um recommend you to open

**[12:50]** this

**[12:53]** and for those who are new to Google

**[12:57]** Collab I believe that a lot of you

**[13:02]** may and [snorts]

**[13:05]** it's keeping long time but um

**[13:10]** you I think you need to do a little

**[13:12]** little a little um process there. Um so

**[13:17]** if you're first time using collab if you

**[13:20]** doubleclick that

**[13:23]** link in the Google drive um you need to

**[13:27]** um

**[13:29]** click like a connect more apps open with

**[13:32]** and connect more apps and

**[13:36]** you need to search up collaboratory

**[13:40]** and to click and install the Google

**[13:44]** collab

**[13:45]** to Open the notebook. Oops.

**[13:55]** It's be taking a moment.

**[13:58]** And if you can if you open,

**[14:02]** you should be seeing screen like this.

**[14:07]** And sorry, I'll try to open

**[14:12]** my notebook.

**[14:21]** Um,

**[14:26]** yep.

**[14:39]** just forget about this. Um

**[14:42]** yeah, so this is the notebook

**[14:46]** and just make it bigger. And if you um

**[14:51]** open this notebook um you might actually

**[14:54]** want to copy in your own drive since

**[14:58]** it's I I don't I'm not sure if you you

**[15:01]** need to do this but um you can just um I

**[15:04]** recommend you to click file and save a

**[15:08]** copy in drive so that you can make your

**[15:11]** copy in your own drive and yeah

**[15:16]** so

**[15:18]** without further ado

**[15:22]** I'll move on to the next video. So,

**[15:25]** yeah, I'll come back in around like five

**[15:28]** to six minutes. Yeah.
