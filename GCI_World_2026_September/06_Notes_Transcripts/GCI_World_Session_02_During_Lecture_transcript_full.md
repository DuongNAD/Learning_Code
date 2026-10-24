# Session 2 During Lecture - Transcript

- Video URL: https://www.youtube.com/watch?v=Xg4QkVg7PAQ
- Language: en

---

**[00:00]** We will begin lecture two on a

**[00:25]** manage your data in Python. Then we will

**[00:28]** look at onedimensional.

**[00:31]** >> Just realized

**[00:33]** that you might

**[00:35]** not hearing the audio.

**[00:39]** Hold on a second. Sorry.

**[00:49]** How about this now?

**[00:57]** I think you can.

**[00:58]** >> We will begin lecture two on efficient

**[01:00]** data manipulation using non-fi.

**[01:03]** Throughout the next three lectures, we

**[01:06]** will look at different types of Python

**[01:08]** libraries that are often used for data

**[01:10]** science. This lecture will specifically

**[01:13]** focus on the NumPy library.

**[01:16]** First, I will introduce how to use NumPy

**[01:18]** to create ND array, a convenient and

**[01:21]** useful way to store and manage your data

**[01:24]** in Python. Then we will look at

**[01:26]** one-dimensional arrays to learn how

**[01:28]** numpy behaves such as universal

**[01:31]** functions that enable elementwise

**[01:33]** calculations without loops, broadcasting

**[01:36]** that allows operations on arrays of

**[01:38]** different shapes, aggregation functions

**[01:41]** to compute core statistics, and indexing

**[01:44]** that helps extracting individual values

**[01:46]** or entire subarrays for quick data

**[01:49]** reorganization or analysis. We will then

**[01:52]** look at the case of 2D arrays. When we

**[01:55]** extend to 2D, we will see how concepts

**[01:58]** such as axis and index specification

**[02:01]** become important.

**[02:03]** This class will focus on working with 1D

**[02:06]** and 2D arrays. We will not explore 3D or

**[02:10]** higher dimensional arrays this time and

**[02:12]** we'll skip more advanced topics like

**[02:15]** defining machine learning models or

**[02:17]** diving deep into linear algebra

**[02:19]** concepts.

**[02:21]** Before we get into Numpy, let's review

**[02:24]** some of the basics of Python grammar.

**[02:27]** First, variables were names that act as

**[02:30]** references to objects or values stored

**[02:32]** in memory. Whatever on the right side of

**[02:35]** the equals sign was stored into whatever

**[02:37]** was written on the left side of the

**[02:39]** sign, which can then be evaluated or

**[02:41]** referenced.

**[02:43]** Operators are symbols to indicate some

**[02:45]** kind of calculation between two

**[02:47]** variables. There are several types of

**[02:50]** operators such as arithmetic operators

**[02:52]** and comparison operators.

**[02:55]** Collections are a type of data structure

**[02:57]** that stores multiple values in some

**[03:00]** organized structure. Depending on the

**[03:02]** structure, it can be categorized into

**[03:05]** ordered management where order of the

**[03:07]** values matter such as lists and tpples

**[03:10]** and keyword management where order does

**[03:13]** not matter.

**[03:15]** In particular, a list is a type of data

**[03:18]** structure that stores multiple values in

**[03:21]** sequential order. Each value is assigned

**[03:24]** an index which indicates where the value

**[03:26]** is stored in that list.

**[03:28]** Two-dimensional lists can also be

**[03:30]** created as lists of lists. Similarly to

**[03:34]** lists, we can access specific values or

**[03:37]** elements by specifying the location

**[03:39]** using a process called indexing or

**[03:42]** slicing.

**[03:44]** Finally, for statements are a type of

**[03:46]** operation used to repeat the same

**[03:48]** process over multiple cases. What we

**[03:51]** loop over can be arbitrary. It can be

**[03:54]** some range, some list-like structure,

**[03:56]** and so on.

**[03:58]** Now, let's start by looking at what

**[04:00]** numpy is for and how to get started with

**[04:03]** it. Data mining is often described as a

**[04:06]** process to discover and extract valuable

**[04:09]** insights from large data sets. Christm

**[04:13]** is a framework which is used for smooth

**[04:15]** transition from understanding the

**[04:17]** business problem and the data itself

**[04:20]** through data preparation and modeling

**[04:23]** all the way to evaluation and expansion

**[04:26]** of our findings.

**[04:28]** The main goal here is to learn basic

**[04:30]** data manipulation using numpy so raw

**[04:33]** data can be transformed into a form that

**[04:36]** is ready for more advanced analyses

**[04:38]** later on.

**[04:40]** NumPy is a Python library suited for

**[04:43]** complex scientific computations. In

**[04:46]** Python, there are many kinds of

**[04:48]** libraries or collections of tools and

**[04:51]** functions that people can use to perform

**[04:53]** common tasks without having to write the

**[04:55]** code from scratch themselves. You can

**[04:58]** choose to use whichever library you want

**[05:00]** to use that best suits the task. Numpy

**[05:03]** is a library for handling large

**[05:05]** multi-dimensional arrays using a data

**[05:08]** structure named numpy.nd array using

**[05:11]** universal functions. It can handle

**[05:14]** intricate calculations without loops.

**[05:16]** Numpy is primarily written in C which

**[05:19]** makes its operations very fast.

**[05:22]** Additionally, NumPy also offers a broad

**[05:25]** range of functions for scientific

**[05:27]** computing. So plenty of tools are at our

**[05:30]** disposal for exploring and analyzing

**[05:32]** data. For example, we can simply write

**[05:35]** some equals a + b to add two arrays,

**[05:39]** which is much quicker than creating a

**[05:41]** new list, looping over every index, and

**[05:44]** appending the results. This simplicity

**[05:47]** means there will be less time to spend

**[05:49]** on repetitive tasks, and more time

**[05:51]** exploring the data.

**[05:54]** Now that we understand what numpy is,

**[05:56]** let's begin using it. As a convention,

**[05:59]** numpy is abbreviated as np, which makes

**[06:02]** the code shorter and easier to read. To

**[06:06]** import numpy into Python script, write

**[06:08]** import numpy as np. Using this

**[06:11]** abbreviation not only saves time when

**[06:14]** typing, but also helps keep the code

**[06:16]** clean and consistent.

**[06:19]** We can use NPI's functions by typing np

**[06:22]** followed by a dot and the function name

**[06:25]** then passing the object we want to

**[06:27]** process inside the parenthesis. For

**[06:29]** example, if we want to create an array,

**[06:32]** simply write array equals np.ray of 568.

**[06:38]** Here array is the function being used

**[06:41]** and 568 is the list converted into a

**[06:44]** numpy array. This straightforward syntax

**[06:47]** allows us to perform a wide range of

**[06:49]** operations on the data easily while

**[06:52]** making the code cleaner and more

**[06:54]** efficient.

**[06:56]** It's important to remember that

**[06:57]** functions are not something you need to

**[06:59]** memorize, but rather something you

**[07:01]** should look up when needed. Any library

**[07:04]** offers a vast array of functions to

**[07:06]** handle various tasks, and trying to

**[07:09]** remember all of them can be

**[07:10]** overwhelming. Instead, focus on

**[07:13]** understanding the core concepts and know

**[07:16]** how to efficiently find the functions

**[07:18]** you require. If there's a particular

**[07:20]** operation you'd like to try, don't

**[07:22]** hesitate to search for it in the

**[07:24]** official documentation or other reliable

**[07:27]** resources.

**[07:29]** Now, let's get into using numpy for 1D

**[07:31]** array.

**[07:37]** I'll just stop

**[07:39]** >> here moment and I think

**[07:44]** lot of you are facing that you cannot

**[07:48]** open this n book right I think yeah I

**[07:52]** wasn't able to open this book too so

**[07:56]** we're just figuring out um this issue at

**[08:01]** the moment so um

**[08:04]** out.

**[08:06]** Yeah. So, I'll just go back to the

**[08:07]** video, but um once that issue

**[08:12]** solves resolved, um I'll move on to the

**[08:16]** hands-on exercise.

**[08:20]** Before we dive into not by arrays, let's

**[08:23]** review Python's built-in data type

**[08:25]** called a list. A list is simply a

**[08:28]** collection of values enclosed in square

**[08:30]** brackets and separated by commas. For

**[08:33]** example, you can create a list like

**[08:36]** this. List A equals 0 1 2 3 4.

**[08:41]** While lists are versatile and easy to

**[08:43]** use, they aren't always the most

**[08:45]** efficient choice for numerical

**[08:47]** computations, especially when dealing

**[08:49]** with large data sets. This is where

**[08:52]** numpy arrays come into play. In numpy,

**[08:56]** arrays are handled using a data

**[08:58]** structure called numpy. Nd array. This

**[09:01]** ND array is similar to a list but is

**[09:04]** optimized for numerical computations and

**[09:07]** offers a lot more functions. To create

**[09:10]** an ND array, use the np.array function

**[09:13]** and pass in a list. For example, we can

**[09:17]** pass the list of from the previous slide

**[09:19]** to define it as an ND array. With this

**[09:22]** ND array, various nonby functions can be

**[09:25]** applied to perform efficient

**[09:27]** computations on the data. Let's take a

**[09:30]** closer look at how lists compare to

**[09:32]** nonpi.nd array. While a list in Python

**[09:35]** is versatile and can store different

**[09:37]** types of values, this flexibility can

**[09:40]** cause a drawback when performing

**[09:42]** numerical computations as operations

**[09:45]** between lists are often cumbersome and

**[09:48]** inefficient. In contrast, a numpy.nd ND

**[09:52]** array is designed to store elements of

**[09:54]** the same type which not only assists

**[09:57]** smooth arithmetic operations but also

**[10:00]** significantly enhance performance.

**[10:02]** Moreover, handling multi-dimensional

**[10:05]** data with lists requires nested

**[10:07]** structures that can quickly become

**[10:09]** complex and hard to manage. Numpy

**[10:13]** simplifies this process by efficiently

**[10:15]** managing multi-dimensional arrays

**[10:17]** through the concept of axes, allowing us

**[10:20]** to perform complex data manipulations

**[10:23]** with ease.

**[10:27]** Let's look at an example. Please open

**[10:30]** the notebook.

**[10:33]** Um, so I think

**[10:36]** that's not the best way, but I think I

**[10:39]** found a way to open the notebook. Um,

**[10:44]** which is if you um right click this

**[10:48]** notebook and open um click click open

**[10:52]** with and open in the new tab. I think

**[10:55]** you're able to

**[10:59]** open the notebook.

**[11:02]** Yeah. Yeah. I think that works. I'm not

**[11:05]** sure why you cannot

**[11:08]** um that ways. But um well now please um

**[11:13]** use that way to um open the notic.

**[11:17]** So, um I'll just

**[11:21]** um do a little bit of hands on for now.

**[11:27]** And

**[11:32]** so, um at the start, um you need to

**[11:36]** import the library we're using which is

**[11:39]** numpy. So um please click this um you

**[11:44]** need to run the cell

**[11:47]** do numpy

**[11:53]** and I think it should be working.

**[12:01]** Yeah.

**[12:04]** If you see this um green check mark,

**[12:07]** that means

**[12:10]** you're all good to go. And

**[12:16]** yeah, I

**[12:18]** And

**[12:19]** did we go?

**[12:26]** We are running a little bit out of time.

**[12:29]** So I'll

**[12:31]** go back to the lecture video for now.

**[12:34]** I'll coming back and

**[12:40]** like

**[12:41]** few minutes.

**[12:46]** First to handle numpy we need to import

**[12:50]** the library.

**[12:52]** There are two methods to import a

**[12:54]** library.

**[12:56]** You can import the entire library with

**[12:58]** an alias such as import library name as

**[13:01]** alias or you can import specific

**[13:04]** features from the library with from

**[13:06]** library name import feature name.

**[13:10]** Starting with the first method, it is

**[13:13]** common to import numpy with the alias.

**[13:16]** So we will import it this way.

**[13:21]** You can also import specific modules or

**[13:23]** functions from a certain library. To do

**[13:26]** so you can write from library name

**[13:29]** import module name.

**[13:34]** Here we will import random module and

**[13:36]** linel module. Here linel stands for

**[13:40]** linear algebra.

**[13:45]** Now let's take a look at the code.

**[13:50]** First let's look at how to create a

**[13:52]** numpy and d array. Any list-like

**[13:55]** structure such as Python lists and

**[13:57]** tpples can be converted into nonpendd

**[14:00]** array using ep.array function. Take a

**[14:03]** look at the example. We first define a

**[14:06]** Python list and then convert it to array

**[14:09]** using np.ray.

**[14:14]** To convert the nd array back to list, we

**[14:17]** can use the to list method. If a is a nd

**[14:20]** array, we write a do.to to list to

**[14:23]** convert it back to Python list.

**[14:28]** Before we dive further, let me explain

**[14:30]** some key aspects of numpy.

**[14:36]** Why is numpy so good at dealing with

**[14:37]** arrays? This is because numpai's

**[14:40]** functions are universal.

**[14:43]** Universal functions or efk in numpy are

**[14:47]** essential for performing elementwise

**[14:49]** operations on arrays. A EUK operates on

**[14:52]** each element of a ND array, allowing you

**[14:56]** to execute calculations efficiently

**[14:58]** without writing explicit loops. For

**[15:01]** example, if you have two arrays A and B,

**[15:05]** adding them together using A + B will

**[15:08]** produce a new array where each element

**[15:10]** is the sum of the corresponding elements

**[15:12]** in A and B. So if a is 24 and b is 21,

**[15:19]** the result will be 45.

**[15:22]** This operation is not only concise but

**[15:26]** also leverages namp's optimized

**[15:28]** performance because the plus operator

**[15:30]** automatically invokes the euunk and

**[15:33]** p.ab.

**[15:34]** The same principle applies to other

**[15:36]** arithmetic operations such as

**[15:39]** subtraction and multiplication.

**[15:42]** For other arithmetic operations, it

**[15:45]** would look something like this where

**[15:47]** different eupk are called for each

**[15:49]** operation.

**[15:51]** Implementing the code would look like

**[15:52]** this.

**[15:54]** Numpai offers a wide range of functions

**[15:56]** from exponential functions to

**[15:58]** trigonometric functions and much more.

**[16:01]** By leveraging these functions, we can

**[16:04]** handle a wide range of mathematical

**[16:06]** operations seamlessly, making the data

**[16:09]** processing tasks more streamlined and

**[16:12]** effective.

**[16:13]** Compare this with elementwise addition

**[16:16]** using Python lists. When you use the

**[16:19]** plus operator between two lists, it

**[16:21]** doesn't add the corresponding elements

**[16:23]** together. Instead, it concatenates the

**[16:26]** lists, combining them into a single

**[16:29]** list. That means that for addition you

**[16:32]** need to use a for loop instead making

**[16:34]** the code cumbersome. Moreover, trying to

**[16:37]** use other arithmetic operators like

**[16:39]** minus times or divide with lists will

**[16:43]** lead to errors. In contrast, with numpy

**[16:46]** arrays, these operations are

**[16:49]** straightforward and efficient thanks to

**[16:51]** universal functions.

**[16:56]** Let's go back to the notebook.

**[17:01]** To get ourselves more familiarized with

**[17:04]** NumPy, we will actually look at a

**[17:06]** publicly available data set and do

**[17:09]** simple analysis using NumPy.

**[17:13]** We will use a sample data set from Noah

**[17:15]** which contains data of daily temperature

**[17:18]** and precipitation recorded at one of the

**[17:21]** weather observing stations. The data is

**[17:24]** structured in 2D table format. Each row

**[17:27]** represents one entry of data and each

**[17:30]** column represents an attribute of that

**[17:32]** data such as station name, elevation,

**[17:35]** latitude and longitude, recorded date

**[17:39]** and recorded data. In this data set,

**[17:42]** three data are recorded. Maximum

**[17:45]** temperature, minimum temperature, and

**[17:47]** precipitation per day.

**[17:51]** We will load the data set using a nonby

**[17:53]** function enthy.load load txt function.

**[17:56]** Running the cell will download data and

**[17:59]** store it as variable raw.

**[18:04]** In the first half of this lecture, we

**[18:06]** will only use the data from the first

**[18:08]** week. Run the cell to select only the

**[18:11]** data from the first week. We will store

**[18:14]** the data as week 1 t-max, week 1 t-min

**[18:17]** and week 1 PRCP.

**[18:23]** Like Python lists, the length of an

**[18:25]** onedimensional array can be obtained

**[18:27]** using len function. A more common way in

**[18:30]** numpy is to access the shape attribute

**[18:34]** which returns the length per dimension

**[18:36]** of the array in array format.

**[18:42]** Now let's look at some numpy functions

**[18:44]** using the data set. For example, the

**[18:47]** temperature and precipitation are

**[18:49]** measured in t of degrees and t of

**[18:53]** millime respectively. However, it is

**[18:56]** more common to convert them to celsius

**[18:59]** and millime respectively. We can do so

**[19:02]** by dividing the array by 10. For

**[19:04]** example, running week 1 tmax /10 will

**[19:08]** divide each value in the array. Run the

**[19:11]** code and you will see how the operation

**[19:13]** is universal.

**[19:18]** We can then calculate the temperature

**[19:19]** range. Week one t-max minus week 1 t

**[19:23]** min.

**[19:27]** Other functions such as max, sum, mean,

**[19:30]** and standard deviation are also

**[19:33]** implemented in numpy.

**[19:38]** One point to note is that numpy treats

**[19:40]** division by zero slightly differently.

**[19:43]** In standard Python, trying to divide a

**[19:46]** number by zero led to zero division

**[19:48]** error.

**[19:52]** However, in numpy, this will result with

**[19:55]** an nd array of insf or epi. INF to be

**[20:00]** precise represents infinity. This means

**[20:03]** that although the code will not

**[20:05]** terminate, you may experience issues

**[20:07]** when trying to do further analysis using

**[20:09]** the returned array.

**[20:14]** Other math functions are also computed

**[20:17]** universally. For example, one can

**[20:20]** convert skewed data using a log

**[20:22]** function. Converting back is also

**[20:24]** universal.

**[20:29]** Now let's look at how NPI handles

**[20:31]** conditional operations with NDR. This is

**[20:39]** >> um so I want to look at

**[20:44]** the practice question in the notebook

**[20:49]** is

**[20:51]** practice question 2.1. So please open

**[20:56]** this section.

**[20:58]** Um in this question oh um what it's

**[21:01]** asking me is to create two

**[21:05]** one-dimensional np dot in the array

**[21:08]** arrays with a length of three with one

**[21:14]** with one with even numbers as elements

**[21:16]** and one with odd numbers elements then

**[21:20]** use the type function to confirm that

**[21:23]** they are type of mp in the array. So um

**[21:28]** here I don't know why

**[21:31]** done but um yeah so we want two arrays

**[21:37]** with even numbers and odd numbers so

**[21:41]** we're just going to call it a even

**[21:47]** this suggestion generative AI is um she

**[21:51]** sent me as but um yeah Um

**[21:56]** going to make it red.

**[22:00]** Yeah. So we're just going to call it

**[22:02]** even and odd and two four and six.

**[22:08]** One, three, and five.

**[22:11]** Then we can just try print it

**[22:17]** even and print

**[22:21]** print

**[22:22]** odd.

**[22:25]** So there it um it works fine and what

**[22:32]** it's also asking me is use the type

**[22:35]** function to confirm that they are type

**[22:37]** of um npd array. So want to print

**[22:45]** type

**[22:47]** even. So basically yeah

**[22:51]** let's see how it goes.

**[22:54]** Yeah, it's

**[22:56]** a numpy in the array type. So yeah, it

**[23:01]** works.

**[23:03]** It's just um

**[23:06]** just the basic and yeah.

**[23:11]** And the second question

**[23:16]** is add the two arrays that you created

**[23:19]** in number one and confirm that it

**[23:22]** results in element wise addition of the

**[23:26]** two arrays.

**[23:29]** So just we just need to add these.

**[23:34]** Yeah. Print

**[23:36]** try even plus odd and see how it goes.

**[23:44]** So yeah, it seems like it's working as a

**[23:50]** element wise edition.

**[23:52]** If we um try a Python list

**[23:58]** even

**[24:03]** 2 4 six

**[24:08]** I think they are talking about an N too

**[24:13]** right?

**[24:17]** Uh yeah.

**[24:20]** Um if you're curious, just try every

**[24:23]** time even and odd.

**[24:28]** I'm going to see how it goes in Python

**[24:32]** list

**[24:33]** that

**[24:36]** even plus odd.

**[24:41]** Yeah. So it works differently. Um you

**[24:44]** can see easily see the difference that

**[24:47]** for Python list which is above

**[24:52]** that one

**[24:54]** it's just adding the entire list.

**[24:57]** However, for numpy arrays, um it is

**[25:02]** adding the elements by elements 1 + 2 3

**[25:09]** and 4 + 3 7 and 6 + 5

**[25:14]** 11. So yeah.

**[25:19]** And for number three,

**[25:22]** it is about um asking me to normalize

**[25:28]** um

**[25:32]** and

**[25:33]** output a one mention array that inputs

**[25:37]** normalized. And this question is a

**[25:40]** little bit um more complicated and I

**[25:43]** don't think I have a time to talk about

**[25:46]** in deeps but um

**[25:51]** what I can tell is um yeah you can give

**[25:54]** it a go if you curious always and

**[25:59]** it what it's asking me us is

**[26:05]** it's about a vector and

**[26:09]** you want to um

**[26:13]** you want to change the length of the

**[26:16]** vector, but you don't want to change its

**[26:20]** direction. So yeah,

**[26:23]** that's basically what it's um doing.

**[26:29]** Yeah. Oopsie.

**[26:35]** And then

**[26:37]** next section is about indexing. So I'm

**[26:40]** going to go back to texture video again.

**[26:46]** Also universal. For example, computing A

**[26:49]** equals to A will compare each element of

**[26:52]** A with itself resulting in true true.

**[26:55]** Similarly, A equals to B compares each

**[26:58]** corresponding pair of elements from A

**[27:01]** and B giving true false. A greater than

**[27:04]** B will return false true. These

**[27:07]** conditional operations are not only

**[27:09]** intuitive but also highly efficient,

**[27:12]** especially for quick filtering and

**[27:14]** analyzing data based on specific

**[27:17]** criteria.

**[27:19]** Again, compare this with conditional

**[27:21]** operation using Python lists. When using

**[27:24]** Python lists, the operation will

**[27:27]** evaluate the entire list and return a

**[27:30]** single boolean value.

**[27:33]** Next, I will explain broadcasting.

**[27:35]** Broadcasting is a powerful feature in

**[27:38]** NumPy to perform operations on arrays of

**[27:41]** different shapes by automatically

**[27:43]** adjusting their dimensions to be

**[27:44]** compatible. This means that when you add

**[27:47]** a scaler to an array, the scaler is

**[27:50]** extended to match the array's shape,

**[27:52]** enabling element-wise operations without

**[27:55]** the need for explicit loops. For

**[27:57]** instance, if you have an array A equals

**[28:00]** 24 and you add a scalar 3, the result is

**[28:03]** 57. This is because scalar 3 is extended

**[28:07]** into array 33. The same concept applies

**[28:11]** to multiplication as well as other

**[28:13]** operations.

**[28:15]** Aggregate functions are essential tools

**[28:18]** in NumPy to summarize the data within an

**[28:20]** array and to a single meaningful value.

**[28:24]** For example, if you have an array 1 2 3

**[28:27]** using npm max will return the maximum

**[28:29]** value of three. If you're looking to

**[28:32]** find the sum of all elements and pome

**[28:34]** will give you six. These aggregate

**[28:36]** functions enable you to quickly gain

**[28:39]** insights into your data.

**[28:44]** Now let's look at broadcasting in

**[28:46]** practice. If you try multiplying a

**[28:48]** scaler with a Python list, it will

**[28:51]** return an error. However, in numpy, the

**[28:54]** multiplication will be applied to each

**[28:57]** element. For example, if you do 2 * a,

**[29:01]** you will get the following result.

**[29:06]** This is equivalent to multiplying an

**[29:08]** array of twos.

**[29:13]** Note that broadcasting doesn't apply for

**[29:15]** all arrays. If you try multiplication

**[29:18]** between arrays with size five and size

**[29:21]** two, it will return an error. The length

**[29:24]** of either array must be one for

**[29:26]** broadcasting.

**[29:30]** Next, let's move on to another aspect of

**[29:33]** using numpy arrays, indexing, which is

**[29:36]** used to extract specific values from a

**[29:38]** numpy array. Suppose there is an array

**[29:41]** containing wind speed at some location

**[29:44]** measured every 30 minutes. We can ask

**[29:47]** some questions such as how can we

**[29:49]** extract data at a certain time? How can

**[29:52]** we extract data within a range? And how

**[29:54]** can we extract data every 60 minutes?

**[29:58]** All these questions can be answered

**[29:59]** using indexing.

**[30:02]** Just like in Python lists, each element

**[30:04]** in an ND array is assigned an index

**[30:07]** starting from zero on the left. To

**[30:09]** retrieve a particular value, simply

**[30:12]** specify its index within square

**[30:15]** brackets. For example, consider this

**[30:18]** array.

**[30:19]** Here the element three is at index one.

**[30:22]** By accessing A1, you obtain the value

**[30:25]** three. Like Python lists, NumPy supports

**[30:29]** negative indexing. Starting from the

**[30:32]** right end of the array, we can count

**[30:34]** minus1, minus2, and so on. This feature

**[30:39]** is particularly useful when you need to

**[30:41]** access elements relative to the end of

**[30:43]** the array which length may vary.

**[30:46]** You can also pass a list to specify

**[30:49]** multiple elements to retrieve from the

**[30:51]** array.

**[30:53]** Slicing is a type of indexing using

**[30:55]** colons. By specifying a slice in the

**[30:58]** format start colon end colon step, you

**[31:01]** can retrieve elements at regular

**[31:03]** intervals from the array. Here the start

**[31:06]** indicates the beginning index. The end

**[31:08]** marks the position where the slice stops

**[31:11]** and the step shows the interval between

**[31:13]** elements to extract. Note that the end

**[31:16]** index is exclusive. So that index is not

**[31:19]** included. In the example here, if you

**[31:22]** want to extract elements starting from

**[31:24]** index one up to index 7, taking every

**[31:27]** other element, you would use the slice 1

**[31:30]** col 7 2. This slice retrieves the

**[31:33]** elements three, 9, and 15.

**[31:37]** You can abbreviate the start, end, and

**[31:40]** step. For example, abbreviating the step

**[31:44]** will default to a step equal to one.

**[31:47]** If you abbreviate the end as well, it

**[31:50]** will continue slicing up to the last

**[31:52]** element.

**[31:54]** If you abbreviate the start, it will

**[31:56]** start slicing from the first element.

**[31:59]** If you only specify the step, it will

**[32:02]** slice the entire array at the specified

**[32:04]** step. Going back to the first quiz, if

**[32:08]** you want to extract the data at 1 p.m.,

**[32:10]** you can index as A2.

**[32:13]** If you want data between 1 p.m. and 4

**[32:16]** p.m., but excluding 4 p.m., you can

**[32:19]** index as A2 8. If you want to extract

**[32:23]** data every 60 minutes, you can index it

**[32:26]** as a colon 2.

**[32:31]** Now let's look at the notebook. Go to

**[32:34]** section 2.3. In this section, we will

**[32:37]** use only the data from January 2010.

**[32:44]** As we just saw, we use square brackets

**[32:47]** to retrieve elements from an array or

**[32:50]** slice an array. For example, we can

**[32:53]** access the t-max from January 1st with

**[32:56]** Jan Tmax 0. Keep in mind that the

**[32:59]** indexing in Python starts from zero.

**[33:05]** Using a negative number will retrieve

**[33:07]** elements counting from the end. For

**[33:10]** example, t-max from January 31st would

**[33:14]** be Jan Tax minus one.

**[33:19]** You can also retrieve multiple elements

**[33:22]** regardless of its order as well.

**[33:27]** Next, let's look at slicing. As we saw

**[33:30]** in the slides, slicing uses square

**[33:33]** brackets with three specifications. The

**[33:36]** start, end, and step index. For example,

**[33:40]** we can access the T-max from the first

**[33:43]** seven days using Jan Tmax 07

**[33:47]** and calculate the average maximum

**[33:49]** temperature.

**[33:53]** Also, we can look at precipitation on

**[33:56]** every Friday using genp0

**[33:59]** col 7.

**[34:04]** Let's move on to 2D arrays. We can

**[34:07]** actually reuse most of the concepts that

**[34:09]** we covered in 1D arrays.

**[34:12]** Just as we created a one-dimensional

**[34:14]** array earlier, a two-dimensional array

**[34:17]** can be formed by nesting lists within

**[34:19]** another list. This structure organizes

**[34:22]** data into rows and columns or in

**[34:25]** mathematical terms, matrices. Each row

**[34:28]** can represent a data entry and each

**[34:31]** column can represent an attribute. Note

**[34:34]** that in Python you can write with line

**[34:37]** breaks which helps improve readability

**[34:40]** especially with larger data sets.

**[34:43]** As you may have imagined universal

**[34:45]** functions in numpy are extended to

**[34:48]** n-dimensional arrays. This means that

**[34:50]** you can perform elementwise arithmetic

**[34:53]** operations on multi-dimensional data

**[34:55]** just as effortlessly as you do with

**[34:58]** one-dimensional arrays. For example,

**[35:00]** consider two 2D arrays A and B. When you

**[35:04]** add them together using A + B, NPI

**[35:07]** automatically adds each corresponding

**[35:09]** pair of elements, resulting in a new

**[35:12]** array where each element is the sum of

**[35:14]** the elements from A and B. This is the

**[35:18]** same for subtraction as well as other

**[35:20]** operations.

**[35:22]** Broadcasting is also applied just like

**[35:25]** 1D arrays. This means that when

**[35:27]** operating a scaler with a 2D array, the

**[35:31]** scaler is extended to match the array's

**[35:33]** shape. When you operate with a 2D array

**[35:36]** with one dimension of size one, it will

**[35:39]** extend in that direction to match the

**[35:41]** dimensions.

**[35:42]** If array is size 3x 1 and array B is

**[35:46]** size 2, then both arrays will be

**[35:48]** extended to match the dimensions of each

**[35:50]** other. This results in both arrays

**[35:53]** extended to shape 3x two. Understanding

**[35:56]** the concept of axis is essential when

**[35:59]** working with multi-dimensional arrays in

**[36:01]** numpy. An axis defines the direction

**[36:04]** along which operations are performed

**[36:06]** within an nd array.

**[36:09]** For example, consider a one-dimensional

**[36:12]** array like the one on the left. Since

**[36:14]** there's only one dimension, the axis is

**[36:17]** zero and any operation you perform will

**[36:20]** apply to the entire array. For a

**[36:23]** two-dimensional array like the one on

**[36:25]** the right, specifying axis zero means

**[36:28]** you are focusing on the rows.

**[36:31]** On the other hand, specifying axis one

**[36:34]** means the columns.

**[36:36]** This might be easier to understand when

**[36:38]** the arrays are written flat, especially

**[36:41]** for arrays with more than three

**[36:43]** dimensions.

**[36:47]** Aggregation is also almost the same for

**[36:50]** multi-dimensional arrays. The biggest

**[36:52]** difference is that arrays have more than

**[36:55]** one dimension. So you need to specify

**[36:57]** which dimension you want to apply the

**[36:59]** function. Imagine having a table where

**[37:01]** the rows represent subjects and the

**[37:04]** columns represent different students.

**[37:07]** You might wonder what are A and D's

**[37:09]** highest scores or what are the highest

**[37:11]** scores for each subject. Using

**[37:14]** aggregation functions, you can easily

**[37:16]** answer these questions if the dimension

**[37:19]** is specified correctly.

**[37:21]** If you just apply epmax, you will get

**[37:24]** the maximum score of all students in all

**[37:26]** subjects.

**[37:28]** With multi-dimensional arrays, you can

**[37:31]** specify the axis to operate the function

**[37:34]** using the axis argument by applying epax

**[37:37]** axis zero. Numpy performs aggregation

**[37:41]** column-wise and returns the highest

**[37:43]** score for each student.

**[37:46]** If you change to epimeax axis one, numpy

**[37:49]** examines each row individually and

**[37:51]** returns the highest score in each

**[37:54]** subject.

**[37:55]** This applies to other functions as well,

**[37:57]** such as calculating the minimum, sum,

**[38:00]** mean, standard deviation, and more.

**[38:07]** Now, let's return to the notebook. Go to

**[38:10]** section 2.4.

**[38:17]** Um, so I'm going to pause post a video

**[38:22]** moment and I want us to do a practice

**[38:27]** question again

**[38:29]** for question 2.2.

**[38:32]** Yeah. Before we further into the 2D

**[38:36]** arrays

**[38:38]** and the notebooks. Um and I think when

**[38:43]** I'm looking at these questions I think a

**[38:48]** lot of you

**[38:50]** finding little bit difficult and like

**[38:53]** fast and there I know there are a lot of

**[38:57]** information and I think you don't need

**[39:01]** to understand everything

**[39:04]** for now. Um I think it is very hard to

**[39:09]** just understand everything um just um

**[39:13]** listening one time. So um I recommend

**[39:17]** you to maybe try to understand

**[39:22]** the

**[39:25]** question number one level which is not

**[39:30]** that hard I find.

**[39:34]** And then you can um

**[39:37]** your buys um by watching recordings or

**[39:42]** um the slides.

**[39:46]** So yeah and in this question

**[39:50]** it's asking me to using the array

**[39:54]** January t-max that we built on the above

**[40:01]** create a new array

**[40:03]** T-max Monday month that contains the

**[40:07]** maximum temperatures of all Mondays in

**[40:11]** January.

**[40:12]** As mentioned previously, January 1st is

**[40:15]** a Friday, so um we don't really have a

**[40:20]** lot of time, so I'll keep it um

**[40:25]** fast. But

**[40:28]** assuming to create t-max,

**[40:31]** then what you need to

**[40:36]** think about in here is um this um AI is

**[40:40]** going to do it for me anyways. But um

**[40:43]** no, it's not what I want to do.

**[40:50]** You need to note that um in numpy I

**[40:55]** think it's in Python 2 um the index

**[40:58]** doesn't start from one. Yeah, that's

**[41:02]** step one point. So in in this case we

**[41:06]** want all the Mondays and then the f

**[41:10]** January 1st is start um starting from

**[41:14]** Friday. So it's Friday,

**[41:17]** Saturday, Sunday and Monday. So there is

**[41:20]** four

**[41:22]** days.

**[41:24]** So that um but you don't want to put

**[41:27]** four in here since it starts from zero.

**[41:30]** So 0 1 2 3. So you need to put three at

**[41:34]** first.

**[41:36]** then

**[41:38]** these um

**[41:44]** think you've covered in here is slicing.

**[41:47]** So for the rows um the next slicing row

**[41:51]** is for the end. So we don't need it for

**[41:55]** now.

**[41:56]** Then for the steps, the um last

**[42:01]** element, the steps, you want

**[42:06]** all the max temperatures of all Mondays.

**[42:09]** Therefore, you want it to make it to

**[42:14]** every week, right? So, left seven days.

**[42:19]** That's it. Oh, I think you need to run

**[42:23]** these all all these cells

**[42:27]** now, but it should be working.

**[42:35]** The next question, it's a little bit

**[42:37]** seems like a little bit difficult, but

**[42:41]** um it's not [clears throat] that hard.

**[42:44]** It's just asking me to calculate the

**[42:46]** average max temperature of all Monday in

**[42:49]** January and standard deviation of all

**[42:54]** max temperature of all Mondays in

**[42:56]** January. So, and that these hints um are

**[43:01]** talking about the standard deviation how

**[43:04]** do you the formula and how do you

**[43:07]** how what what is going on and something

**[43:09]** like that. But like when you're using

**[43:12]** Numpy, you can [snorts] skip these um

**[43:17]** steps by just using

**[43:20]** a

**[43:25]** I'm not sure where it covers but anyways

**[43:32]** you just you can just use the

**[43:37]** let me so for standard deviation.

**[43:40]** Standard deviation

**[43:43]** temperature

**[43:45]** max uh Monday

**[43:50]** Monday

**[43:53]** you can just use standard deviation

**[43:58]** then t-max Monday. So that that just

**[44:03]** gives an answer for this question.

**[44:08]** Um and that um works for

**[44:15]** average mean which is mean too. Um yeah

**[44:20]** so I'll move on to the lecture video.

**[44:25]** Here we will look at 2D arrays but the

**[44:28]** same thing applies to higher dimensional

**[44:30]** arrays as well.

**[44:32]** As explained, creating a 2D array in

**[44:35]** numpy is almost identical to creating a

**[44:38]** 1D array by using epi.array function.

**[44:42]** However, there is also a reshape

**[44:44]** function which allows you to resize your

**[44:46]** array in the way you like. For example,

**[44:49]** instead of defining a 3x 2 matrix from

**[44:52]** the beginning, you can first create a 1D

**[44:54]** array and then reshape into 3x two. Note

**[44:58]** that the total number of elements have

**[45:00]** to match before and after the reshaping.

**[45:06]** Another useful aspect of reshaping is

**[45:09]** that you do not need to specify all

**[45:10]** axes. For example, in the same example,

**[45:14]** if you specify the first axis to have

**[45:16]** three rows, you already know the other

**[45:19]** axis will have two columns because the

**[45:21]** total number of elements is six. So you

**[45:24]** can just write minus one and numpy will

**[45:27]** do the rest for you. Of course, if you

**[45:29]** try to specify the first axis to have

**[45:32]** four rows, it will return an error

**[45:34]** because six is not divisible by four.

**[45:39]** Let's move on to section 2.4.2.

**[45:42]** Here we will treat the entire Noah data

**[45:44]** set as a 2D array.

**[45:47]** Math operations are the same for 2D

**[45:50]** arrays. It will be applied elementwise.

**[45:53]** If we divide the data set by 10, this

**[45:56]** operation will be done universally.

**[46:02]** Move on to section 2.4.3.

**[46:08]** For multi-dimensional arrays, we call

**[46:11]** each dimension an axis. If the array is

**[46:14]** 2D, the first axis is the row and the

**[46:17]** second axis is the column.

**[46:20]** For different kinds of operations, you

**[46:23]** can specify the axis number to calculate

**[46:25]** that operation along a certain axis. For

**[46:28]** example, just ep.mminx will return the

**[46:32]** smallest number in the data set.

**[46:34]** However, writing np.mminxis0,

**[46:37]** we can access the lowest value for

**[46:40]** t-max, t min and prcp respectively.

**[46:47]** In such cases, the dimension of the

**[46:49]** array will be reduced. If you want to

**[46:52]** keep the dimensions as a 2D array, you

**[46:54]** set the keep dims argument to true.

**[46:58]** Now, let's return back to the slides.

**[47:02]** Continuing

**[47:04]** with this same example from before of a

**[47:07]** 2D array representing students scores in

**[47:10]** different subjects, let's explore how to

**[47:12]** extract specific elements using

**[47:14]** indexing. You might wonder what is

**[47:17]** student D's math grades or what are AB

**[47:20]** and C's grades in English and Spanish.

**[47:24]** For better understanding of indexing in

**[47:27]** 2D arrays, recall the flattened version

**[47:29]** of writing 2D arrays.

**[47:32]** To extract a specific element, you need

**[47:35]** to specify the index for all the axis.

**[47:38]** For 2D arrays, you need to pass two

**[47:41]** indexes separated by a comma. The first

**[47:44]** index will be used for the first axis or

**[47:47]** the row and the second index will be

**[47:49]** used for the second axis, the column.

**[47:52]** You can also use negative indexing as

**[47:55]** well. You can extract multiple elements

**[47:58]** along an axis by using slicing. For

**[48:01]** example, you can write a zero which is

**[48:04]** short for a zon to extract only the

**[48:07]** first row of the array. Recall how the

**[48:10]** colon was used for slicing 1D arrays. So

**[48:14]** a colon without any specification of

**[48:16]** start or end index means to take all the

**[48:19]** elements along that axis.

**[48:22]** Similarly, if you want to extract column

**[48:24]** one from the array, you would write a

**[48:26]** colon one. For axis one and more, you

**[48:29]** cannot abbreviate the colon.

**[48:32]** Finally, you can slice along multiple

**[48:35]** axis to extract consecutive elements. In

**[48:38]** this example, we are extracting elements

**[48:41]** up to index one along axis zero and all

**[48:44]** elements after index one along axis one

**[48:48]** resulting in 2x3 array.

**[48:51]** While basic indexing allows us to access

**[48:53]** elements using simple row and column

**[48:56]** numbers, there are times when we need to

**[48:58]** extract elements that are scattered

**[49:00]** across different positions within an

**[49:02]** array.

**[49:04]** Suppose we want to extract the elements

**[49:06]** 2 and 12 from this array. These elements

**[49:09]** are located at distinct positions. Two

**[49:12]** is in the first row, second column while

**[49:15]** 12 is in the third row, fourth column.

**[49:18]** To achieve this, we can use advanced

**[49:20]** indexing.

**[49:22]** Depending on how we specify the indices,

**[49:24]** we could either extract them in a single

**[49:27]** row or column.

**[49:29]** When working with multi-dimensional

**[49:31]** data, there are specific rules that help

**[49:34]** us extract elements located at various

**[49:36]** positions efficiently.

**[49:39]** The first rule is axis- wise indexing,

**[49:42]** meaning we specify indices for each axis

**[49:45]** separately. In a two-dimensional array,

**[49:48]** this means providing one set of indices

**[49:50]** for the rows axis zero and another set

**[49:54]** for the columns axis one. The second

**[49:57]** rule shape and position preservation

**[50:00]** ensures that the structure of the output

**[50:03]** array matches the arrangement of the

**[50:05]** specified indices. This means that the

**[50:08]** extracted elements retain their relative

**[50:10]** positions based on how the indices were

**[50:12]** provided, maintaining the integrity of

**[50:15]** the data structure.

**[50:17]** Lastly, the rule of omitting notation

**[50:20]** encourages us to simplify our indexing

**[50:22]** expressions by leveraging NPI's

**[50:25]** broadcasting feature whenever possible.

**[50:28]** This allows for more concise and

**[50:30]** readable code. Let's look at each rule

**[50:33]** in more detail.

**[50:35]** The first rule axis wise indexing means

**[50:38]** that we pass the indexes as lists. One

**[50:41]** for axis 0 and another for index one and

**[50:45]** so forth. In the example 2 and 12 are

**[50:49]** located at index 01 and index 2 3

**[50:53]** respectively. We organize them so that

**[50:55]** the indexes are stored in separate lists

**[50:58]** for each access. As a result, a0213

**[51:03]** returns an array 212.

**[51:06]** The second rule ensures that the shape

**[51:08]** and positions of the elements in the

**[51:10]** output array align with the indices you

**[51:13]** provide. For example, consider changing

**[51:16]** the indexing of the previous example so

**[51:18]** that its shape is one by two array.

**[51:22]** Now the output shape is also size one

**[51:24]** two retaining the shape of the indexing.

**[51:28]** The third rule is omitting notation.

**[51:31]** Broadcasting applies to advanced

**[51:33]** indexing as well. So you can abbreviate

**[51:35]** the indexing to improve readability. For

**[51:38]** example, suppose we want to extract two

**[51:41]** non-consecutive elements along axis

**[51:43]** zero. We could specify axis zero for

**[51:46]** both elements, but we can just replace

**[51:49]** it with a single zero.

**[51:52]** Similarly, if we want to extract four

**[51:54]** elements as described in the slide, we

**[51:57]** can abbreviate both the indexes of axis

**[51:59]** 0 and one by shaping the index of axis 0

**[52:03]** as a single column and the index of axis

**[52:06]** one as a single row. Broadcasting will

**[52:09]** handle this so that it automatically

**[52:11]** aligns their shapes and returns an array

**[52:14]** and 2x two shape.

**[52:16]** Finally, of course, you can combine

**[52:18]** basic indexing and advanced indexing to

**[52:21]** extract elements from arrays in whatever

**[52:24]** way you wish.

**[52:26]** So, if we go back to the quick quiz from

**[52:28]** earlier, the answer to the first

**[52:30]** question will be indexing the array at

**[52:32]** 13. To extract A, B, and C's grades in

**[52:37]** English and Spanish, we would combine

**[52:40]** basic and advanced indexing as shown in

**[52:43]** the slide.

**[52:47]** Let's take a look at the notebook again.

**[52:49]** Go to section 2.5.1.

**[52:53]** Indexing for 2D arrays is the same as

**[52:56]** indexing for 2D lists by using two

**[52:59]** square brackets.

**[53:03]** However, what's different is that you

**[53:06]** can use just one bracket with commas to

**[53:08]** extract a single element. Also, if you

**[53:11]** want to extract several rows along a

**[53:13]** certain axis, you need to use two square

**[53:16]** brackets and a nested structure.

**[53:22]** Next, let's move to section 2.5.2 to

**[53:25]** look at some examples of advanced

**[53:27]** indexing.

**[53:31]** If we want to extract elements at 0 1

**[53:33]** and 2 1, we can specify 0 and two along

**[53:37]** axis 0 and one along axis one. Depending

**[53:41]** how you write 0 and two, the output will

**[53:44]** be either 2x one array or one by two

**[53:46]** array.

**[53:51]** Next, if we want to extract elements at

**[53:53]** 2 1 and 2 3, we specify two along axis 0

**[53:57]** and 1 and 3 along axis 1.

**[54:04]** Now, if we want to extract elements at 0

**[54:06]** 1, 03, 2, 1, and 2 3, we write 02 along

**[54:12]** axis 0 and 1 3 along one. Here we will

**[54:16]** need to be careful to write 02 as 2x 1

**[54:20]** array and 1 3 as 1 by 2 array. If we for

**[54:24]** example write both as a simple list it

**[54:27]** will extract elements at 01 and 2 3.

**[54:33]** Since this way of writing is complex

**[54:36]** especially for higher dimensional arrays

**[54:39]** there is a function called numpy x.

**[54:45]** Next, let's move on to slicing. Again,

**[54:48]** slicing in 2D is also similar to slicing

**[54:51]** in 1D. For example, X 5 will return the

**[54:56]** first five rows of X, the Noah data set.

**[55:02]** We can retrieve T-max and T-min on a

**[55:05]** 3day span using X col 32.

**[55:12]** In multi-dimensional arrays, we can use

**[55:15]** a single colon to skip a certain axis.

**[55:18]** For example, to retrieve t min and prcp

**[55:22]** for all rows, we write x col minus 2

**[55:26]** colon.

**[55:30]** Finally, let's talk about boolean

**[55:32]** indexing. Boolean indexing allows us to

**[55:35]** filter elements based on a condition.

**[55:38]** For example, imagine we have a

**[55:40]** two-dimensional array A that looks like

**[55:42]** this. If we want to select elements that

**[55:45]** are divisible by three, we can apply the

**[55:48]** condition a percent 3 equals to zero.

**[55:51]** This condition creates a boolean array

**[55:54]** where each element is true if it meets

**[55:56]** the condition and false otherwise.

**[55:59]** By using this boolean array to index a,

**[56:03]** numpy will return a one-dimensional

**[56:05]** array containing only the elements that

**[56:07]** satisfy the condition. This is helpful

**[56:10]** when you want to filter the elements

**[56:12]** that fulfill a certain condition from a

**[56:14]** large data set.

**[56:19]** Let's look at an example of this using

**[56:21]** the notebook. Go to section 2.5.3.

**[56:26]** In the Noah data set, there are certain

**[56:28]** rows where PRCP is equal to 9,999,

**[56:34]** which represents data that was not

**[56:36]** recorded correctly. We can find out by

**[56:38]** creating a boolean array X= to 999.9.

**[56:47]** We can also use Boolean indexing to

**[56:50]** extract only specific axes.

**[56:55]** You can also apply boolean indexing

**[56:57]** along only a certain axis or use it for

**[57:00]** other functions such as ex function.

**[57:06]** Let's take a moment to recap what we've

**[57:08]** learned about numpy this week. Numpy is

**[57:11]** an essential library for performing data

**[57:13]** manipulation efficiently in Python. We

**[57:16]** started by learning how to create an ND

**[57:19]** array using the np.array function.

**[57:23]** We then explored how NPI's functions are

**[57:25]** universal, letting us perform

**[57:28]** elementwise calculations without the

**[57:30]** need for loops. Broadcasting was another

**[57:33]** key topic, enabling us to operate on

**[57:35]** arrays of different sizes by

**[57:37]** automatically adjusting their shapes to

**[57:40]** match. Understanding indexing and the

**[57:43]** concept of axes in n-dimensional arrays

**[57:45]** was crucial as it helped us extract

**[57:48]** specific elements or subarrays with

**[57:50]** ease.

**[57:52]** Aggregation functions are perfect for

**[57:54]** calculating statistics along each axis

**[57:57]** of our data. Whether it's finding the

**[57:59]** maximum value, calculating the sum, or

**[58:03]** determining the average, these functions

**[58:05]** help us summarize and interpret our data

**[58:08]** effectively.

**[58:10]** That concludes today's lecture.

**[58:16]** >> All right, everyone.

**[58:20]** So again I think it might be a lot of

**[58:24]** information for

**[58:27]** I think most of you if you are not you

**[58:31]** have not any bit of science or

**[58:33]** mathematics background but [sighs] yeah

**[58:36]** again you just um don't worry about it

**[58:41]** just keep um revising and practicing

**[58:44]** that would really help and

**[58:49]** for Now I there were actually two more

**[58:54]** practice questions but

**[58:56]** only have about 15

**[59:00]** Oops that's not I want to show um have

**[59:05]** 15 minutes left. So, and I've seen that

**[59:11]** quite some of you are

**[59:19]** thinking like curious that how you can

**[59:22]** use these numpy

**[59:27]** into actual

**[59:32]** um like a data science skills and what

**[59:35]** what I can do with the Python and

**[59:40]** all that type of question. And I really

**[59:44]** think

**[59:46]** that

**[59:48]** um for example, if we look at this

**[59:51]** question, it in this question is asking

**[59:54]** me to standardize

**[59:58]** um

**[59:59]** the data in here. and

**[01:00:05]** what what why why um the thing is um

**[01:00:11]** standardize um these

**[01:00:15]** data helps in terms of machine learning

**[01:00:20]** um

**[01:00:21]** for example in these data we have

**[01:00:24]** temperature maximum temperature minimum

**[01:00:28]** temperature and also pre participation

**[01:00:32]** um which is in like mill or degrees. And

**[01:00:36]** they are the these value are really like

**[01:00:40]** different and those the the value

**[01:00:44]** difference

**[01:00:46]** like high or low really um

**[01:00:53]** effect um in the in terms of machine

**[01:00:56]** learning. So that um standardize allow

**[01:01:00]** you to make all the

**[01:01:04]** scale or value to make it um really easy

**[01:01:09]** to compare and yeah.

**[01:01:14]** So yeah and actually in this case you

**[01:01:18]** standardize um

**[01:01:22]** this data um all the rows going to

**[01:01:25]** become for example in the mean would

**[01:01:27]** become zero and for the standard

**[01:01:31]** deviation would become one. So it really

**[01:01:35]** easy to

**[01:01:37]** compare that and

**[01:01:42]** we're talking about numpy and what numpy

**[01:01:45]** does is

**[01:01:47]** it helps to um calculate all all those

**[01:01:51]** values and all those data really fastly

**[01:01:55]** than um the python coding. So that is um

**[01:02:01]** why we are learning um numpy today and

**[01:02:05]** we're going to cover um about more

**[01:02:09]** depths about data science and machine

**[01:02:11]** learning skills um later sessions but

**[01:02:16]** yeah it is just the beginning of these

**[01:02:19]** those

**[01:02:20]** um road maps. So yeah, I hope you stay

**[01:02:28]** in tune and

**[01:02:31]** I really recommend you to revise these

**[01:02:35]** um and lectures.
