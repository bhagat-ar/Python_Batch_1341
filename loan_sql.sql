show databases;
-- 1.Create a database named: bank_loan_db
create database bank_loan_db;
use bank_loan_db;

create table loans (loan_id int primary key auto_increment not null, 
customer_name varchar(50) not null,
email varchar(100) unique not null,
city varchar(30) not null,
loan_category varchar(30) not null,
loan_amount decimal(12,2) not null ,
interest_rate decimal(5,2) default 8.50,
loan_status varchar(20) default "Pending",
loan_tenure int not null,
credit_score int ,
application_date date not null);

-- Insert 20 different customer records into the loans table. 

insert into loans values
(1, 'Rahul Sharma', 'rahul@gmail.com', 'Pune', 'Home Loan', 2500000.00, 9.50, 'Approved', 20, 780, '2025-01-10'),
(2, 'Priya Patel', 'priya@gmail.com', 'Mumbai', 'Personal Loan', 500000.00, DEFAULT, 'Pending', 5, 720, '2025-01-15'),
(3, 'Amit Verma', 'amit@gmail.com', 'Delhi', 'Car Loan', 800000.00, 8.75, 'Approved', 7, 690, '2025-02-01'),
(4, 'Sneha Desai', 'sneha@gmail.com', 'Pune', 'Education Loan', 1200000.00, DEFAULT, 'Pending', 10, 750, '2025-02-05'),
(5, 'Rohit Mehta', 'rohit@gmail.com', 'Ahmedabad', 'Business Loan', 3000000.00, 11.50, 'Rejected', 15, 580, '2025-02-12'),
(6, 'Neha Singh', 'neha@gmail.com', 'Jaipur', 'Home Loan', 4500000.00, DEFAULT, 'Approved', 25, 810, '2025-02-20'),
(7, 'Karan Joshi', 'karan@gmail.com', 'Nashik', 'Car Loan', 650000.00, 9.00, default, 6, 670, '2025-03-01'),
(8, 'Pooja Nair', 'pooja@gmail.com', 'Kochi', 'Personal Loan', 300000.00, DEFAULT, 'Approved', 4, 740, '2025-03-10'),
(9, 'Vikas Gupta', 'vikas@gmail.com', 'Lucknow', 'Business Loan', 2000000.00, 12.50, default, 12, 620, '2025-03-15'),
(10, 'Anjali Rao', 'anjali@gmail.com', 'Bangalore', 'Education Loan', 900000.00, DEFAULT, 'Approved', 8, 790, '2025-03-20'),
(11, 'Suresh Kumar', 'suresh@gmail.com', 'Chennai', 'Home Loan', 3500000.00, 8.25, 'Approved', 20, 830, '2025-04-01'),
(12, 'Kavita Shah', 'kavita@gmail.com', 'Surat', 'Personal Loan', 400000.00, DEFAULT, 'Pending', 3, 650, '2025-04-05'),
(13, 'Arjun Malhotra', 'arjun@gmail.com', 'Delhi', 'Car Loan', 950000.00, 10.00, default, 7, 540, '2025-04-12'),
(14, 'Meera Iyer', 'meera@gmail.com', 'Hyderabad', 'Business Loan', 2500000.00, DEFAULT, 'Approved', 18, 770, '2025-04-18'),
(15, 'Nikhil Pawar', 'nikhil@gmail.com', 'Pune', 'Education Loan', 750000.00, 8.50, default, 10, 700, '2025-05-01'),
(16, 'Divya Reddy', 'divya@gmail.com', 'Hyderabad', 'Home Loan', 5000000.00, DEFAULT, 'Approved', 30, 850, '2025-05-10'),
(17, 'Manish Jain', 'manish@gmail.com', 'Indore', 'Personal Loan', 250000.00, 13.00, 'Rejected', 2, 450, '2025-05-15'),
(18, 'Simran Kaur', 'simran@gmail.com', 'Chandigarh', 'Car Loan', 1100000.00, DEFAULT, default, 8, 730, '2025-05-20'),
(19, 'Aditya Kulkarni', 'aditya@gmail.com', 'Nagpur', 'Business Loan', 1800000.00, 10.50, 'Approved', 15, 680, '2025-06-01'),
(20, 'Riya Kapoor', 'riya@gmail.com', 'Mumbai', 'Education Loan', 600000.00, DEFAULT, 'Pending', 5, 760, '2025-06-10');

select * from loans;

alter table loans add constraint check_loan_amount check (loan_amount > 0),
add constraint check_interest_rate check (interest_rate between 5 and 20), 
add constraint check_loan_tenure check (loan_tenure between 1 and 30),
add constraint check_credit_score check (credit_score between 300 and 850) ;

-- Task 1: Display all records from the loans table.   
select * from loans;

-- Task 2: Display only: customer_name,city ,loan_category ,loan_amount  ,loan_status  
select customer_name,city ,loan_category ,loan_amount,loan_status  from loans;

-- Task 3: Display customers who have taken a Home Loan.
select * from loans where loan_category= "Home Loan";

-- Task 4: Display customers whose loan amount is greater than ₹10,00,000.
select * from loans where loan_amount >1000000;

-- Task 5: Display customers whose credit score is greater than 700. 
select * from loans where credit_score > 700;

-- Task 6:Display all Approved loans. 
select * from loans where loan_status="Approved";

-- Task 7: Display all customers from Pune.
select * from loans where city= "Pune";

-- Task 8:Find the total number of loans. 
select count(loan_amount)  as total_number_loans from loans;

-- Task 9:Find the total loan amount given by the bank.
select sum(loan_amount)  as total_loans_amount from loans;

-- Task 10:Find the average loan amount. 
select avg(loan_amount)  as avg_total_loans from loans;

-- Task 11: Find the maximum loan amount. 
select max(loan_amount)  as maximum_loan_amount from loans;

-- Task 12 :Find the minimum loan amount. 
select min(loan_amount)  as minimum_loan_amount from loans;

-- Task 13 :Find the average credit score of all customers. 
select avg(credit_score)  as avg_credit_score from loans;

-- Task 14 :Find the total number of approved loans.
select count(loan_status) as approved_loans from loans where loan_status= "Approved";

-- Task 15: Find the number of loans in each loan category.
select loan_category, count(loan_amount) from loans group by  loan_category;

-- Task 16 Find the total loan amount for each loan category.
select loan_category, sum(loan_amount) as total_loan_amount from loans group by  loan_category;

-- Task 17 Find the average loan amount for each loan category.
select loan_category,avg(loan_amount)  from loans group by  loan_category;

-- Task 18 Find the maximum loan amount for each loan category.
select loan_category, max(loan_amount) as max_amount from loans group by  loan_category;
 
-- Task 19 Find the number of customers from each city.
select city, count(city)  from loans group by  city;

-- Task 20 Find the total loan amount given in each city.
select city, sum(loan_amount) as total_amount  from loans group by  city;

-- Task 21 Find the average credit score for each loan category.
select loan_category, avg(credit_score) as avg_score from loans group by loan_category;

-- Task 22 Display all loans in ascending order of loan amount.
select * from loans order by loan_amount asc;

-- Task 23 Display all loans in descending order of loan amount. 
select * from loans order by loan_amount desc;

-- Task 24 Display customers in descending order of credit score.
select * from loans order by credit_score desc;

-- Task 25 Display customers in ascending order of customer name.
select * from loans order by customer_name asc;

-- Task 26 Display loan categories based on their total loan amount in descending order.
select loan_category, sum(loan_amount) as total_amount from loans group by loan_category order by total_amount desc;

-- Task 27 Find loan categories having more than 2 loans.
select loan_category, count(loan_category) from loans group by loan_category having count(loan_category) >2;

-- Task 28 Find loan categories where the total loan amount is greater than ₹30,00,000.
select loan_category, sum(loan_amount) from loans group by loan_category having sum(loan_amount)> 3000000;

-- Task 29 Find cities where the average loan amount is greater than ₹8,00,000. 
select loan_category, avg(loan_amount) from loans group by loan_category having avg(loan_amount)> 800000;

-- Task 30 Find loan categories where the average credit score is greater than 700. 
select loan_category, avg(credit_score) from loans group by loan_category having avg(credit_score) >700;

-- Task 31 Find cities having more than 2 customers.
select city, count(city) from loans group by city having count(city)>2;

-- Task 32Find the number of loans in each category, show only categories having more than 2 loans, and arrange the result in descending order of loan count.
select loan_category, count(loan_category) from loans group by loan_category having count(loan_category) >2 order by loan_category desc;

-- Task 33 Find the total loan amount for each loan category, show only categories whose total loan amount is greater than ₹30,00,000, and display the highest total first.
select loan_category, sun(loan_amount) as total_loan_amount from loans group by loan_category having sum(loan_amount)> 3000000 order by total_loan_amount desc;

-- Task 34 Find the average loan amount for each city, show only cities having an average loan amount greater than ₹8,00,000, and sort the result from highest average to lowest average. 
select city, avg(loan_amount) as avg_loan_amount from loans group by city having avg(loan_amount) > 800000 order by avg_loan_amount desc;

-- Task 35 Display all Approved loans and arrange them by loan amount from highest to lowest. 
select * from loans where loan_status="Approved" order by loan_amount desc;

-- Task 36:Display customers whose credit score is greater than 700 and arrange them by credit score in descending order.
select * from loans where credit_score >700 order by loan_amount desc;

-- Task 37 Display Home Loan customers whose loan amount is greater than ₹10,00,000, and arrange them by amount from highest to lowest. 
select * from loans where loan_category= "Home Loan" and loan_amount >1000000 order by loan_amount desc;

-- Task 38 Display Approved loans having a loan amount greater than ₹5,00,000, and arrange them by interest rate in ascending order. 
select * from loans where loan_status="Approved" and loan_amount >500000 order by loan_amount asc;

-- Task 39 Display customers from Pune or Mumbai whose credit score is greater than 650, and arrange them by credit score in descending order.
select * from loans where city in("Pune", "Mumbai") and credit_score > 650 order by credit_score desc;