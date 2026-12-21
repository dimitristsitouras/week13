# Week 13 - Final Assessment 

In this project that will be explained thoroughly in the chapters to come our team has been assigned with the task of creating a program that will be able to accurately distinguish between phishing email and regular email that is safe for company’s employees. Phishing emails are a part of hacking that is widely used to infiltrate company information and can potentially create major problems for organizations. In order to gain the necessary information to start creating our model we made used of “Email Phishing Dataset”, a public dataset that is available on Kaggle (https://www.kaggle.com/datasets/ethancratchley/email-phishing-dataset/data) .

## Data preparation & EDA
Then having obtained the necessary information, we started exploring the data and working on the dataset in order to transform it into a credible and useful form. 
Regarding the dataset itself , it is consisted of 524.846 rows and nine different columns:
•	Num_words – This column refers to the number of words an email contains.
•	Num_unique_words – This column refers to the number of unique words an email contains.
•	Num_stopwords - This column refers to the count of stopwords like “the” or  “and”.
•	Num_links – This column refers to the number of hypelinks in an email.
•	Num_unique_domains – This column refers to unique domains in the email.
•	Num_email_addresses - This column refers to email addresses in the email.
•	Num_spelling_errors - This column refers to the number of spelling errors in the email
•	Num_urgent_keywords - This column refers to the number of words that convey urgency like “urgent”, “verify” or “update”.
•	Label – The column label characterizes the email as safe or phishing email.

In this phase of our project, we used python commands in order to find rows with missing values, but we did not find any. Additionally, we went on to identify all duplicate rows and remove them from our dataset, after which our data consisted of 205.052 rows, opposite to 524.846 we had in the beginning. In this new set 198971 emails were labelled as safe, while 6081 were  phishing emails as we can see in the image, with no negative or invalid counts. 
[newdataset.png]

| Feature | Min | Median | Max |
|---|---|---|---|
| num_words | 0 | 161 | 2,339,682 |
| num_links | 0 | 0 | 824 |
| num_email_addresses | 0 | 0 | 1,150 |
| num_spelling_errors | 0 | 12 | 190,104 |

Additionally, through a correlation matrix containing all features we see that while there is no strong correlation between a single feature and a specific label,  however there are strong correlations between combinations of features themselves like num_words and  num_stopwords. This findings tell us that in order to detect a phishing email we will have to use a combination of features.
 [image correlation matrix]
Moreover, in our dataset the max values are way bigger than the median, which means the data is right skewed, which is a result of a few very long emails or emails with lots of links.
Modeling & Evaluation
After the EDA phase our next step should be building the model which will be detecting phishing in the flow of safe emails.
In order to achieve that, the first step is to separate our clean dataset in train data that will be used exclusively in the training process of our model and test data. The way we decided to this is by keeping a proportion of approximately 97 % safe and almost 3 % unsafe emails per set.
Having prepared the data, we used scaling because of the difference in values between some features like num_words where an outlier reaches a value in the millions and followed logistic regression. Through the results of our model, we understood that Logistic Regression is very aggressive , in the sense that it does identify almost all phishing emails, but at the same time it characterizes as unsafe a lot of regular emails as well. The scores for Logistic Regression are the following:
Accuracy:  0.4042
Precision: 0.0439
Recall:    0.9186
F1-Score:  0.0838
ROC-AUC:   0.6733

Because of these results we decided to follow a different path by using a Random Forrest since that way we believed that it would allow us to take into consideration a more complex combination of multiple features. Once again, we used a similar approach for our data and with the default threshold it did separate the 2 classes in a more efficient way scoring
Accuracy:  0.9706
Precision: 0.5162
Recall:    0.1439
F1-Score:  0.2251
ROC-AUC:   0.8084
 , but still it missed many phishing emails. 
To improve that we lowered the probability threshold to create a better balance between Precision and Recall. After lowering the threshold to 0.25, Random Forest catches double the phishing emails (Recall = 0.2854, F1 = 0.3111) and achieves a better overall balance, though it marks a few more regular emails as phishing.
Accuracy:  0.9625
Precision: 0.3419
Recall:    0.2854
F1-Score:  0.3111

 
## Kedro Project 
In order to enable reproducibility, we also created a Kedro project with two pipelines. The first one is data_processing, which follows the cleaning steps from the EDA phase and automates the checks we previously did manually from describe(), removing rows with missing labels, filling any missing feature values with the median, filtering out negative values and dropping duplicates before exporting a clean data CSV. The second pipeline is data_science, which trains and evaluates the Random Forest model with a threshold of 0.25.

## Conclusion 
In this project as we saw through a step-by-step analysis, we created a model using Random Forrest that we found out to fit better in the task at hand, that with a threshold close to 0,25 we expect to catch approximately 3 out of 10 phishing emails. The task of identifying unsafe email cannot be approached with a simple ruleset, so at this point there is a business decision to be made which will set the trade off between rising the percentage of phishing emails identified, to the false alarms raised. This means that if the company decides to lower the threshold, then the model will catch more phishing emails, but also the number of false alarms will be higher as well. 
