use employee_db;

create table department_details (dep_id int primary key, dname varchar(45) not null, manager varchar(34) not null );
use department_details ;

insert into department_details values(201,"Web Development", "Arti BHgat"),(202,"IT", "Pavan Patil"),(203, "Sales", "Vaibhav Pavan");
select * from  department_details;

create table emp_details (emp_id int primary key, dep_name varchar(45), dep_id int, salry decimal(10,2), foreign key (dep_id) references department_details(dep_id));
desc emp_details;
insert into emp_details values (101, "Arti Bhagat", 201, 45000), (102,"Shivam Raje",202, 34000);
select * from emp_details;

alter table emp_details add constraint emp_dep  foreign key (dep_id) references  department_details(dep_id);