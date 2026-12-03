create database company_db;
use company_db;
create table Employee(emp_id int primary key, emp_name varchar(45) not null,department varchar(56), 
experience int check (experience >=0), salary int check(salary >0), city varchar(45));
desc Employee;

insert into Employee values(1, "Arti BHgat", "IT",2,670000, "Pune"),
(2, "Pooja BHgata", "HR",4,  56000,"Mumbai"),
(3,"Nikita Yadav","Sales",1,450000,"Satara"),
(4,"Ketan Javal","IT", 4,45000,"Pune"),
(5,"Lalit Mani","Sales",5,56000,"Vashim");
insert into Employee values(6, "Manan Lare", "OP",4, 45000,defalt);

select * from Employee;
select * from Employee where department= "IT";
select * from Employee where salary > 70000;
select * from Employee where salary > 50000 and salary <80000;
select * from Employee where salary between 50000 and 80000;
select * from Employee where department in ("IT", "HR"  );
select * from Employee where department not in ("IT"  );

update Employee set city= "Pune" where emp_id=2;
alter table Employee add column rating int;
alter table Employee drop column rating;

select * , bonous(salary, 5) from Employee; 
call get_emp_dep("IT");
select * from emp_details;

create table department_detail (dep_id int, dep_name varchar(45), manager varchar(56));
desc department_detail;
insert into department_detail values (	201	,"Web Development",	"Arti BHgat"),
	(202	,"IT","	Pavan Patil"),
	(203,	"Sales",	"Vaibhav Pavan");
    
select * from department_detail;

alter table department_detail add primary key(dep_id);
alter table department_detail add constraint foreign key (emp_id) references Employee(emp_id);
alter table Employee alter column city set default"Pune";
alter table department_detail modify dep_name varchar(45) not  null;
alter table department_detail rename column manager to Manager;
alter table Employee change salary salary decimal(10,2);
alter table Employee modify salary int;
alter table department_detail  drop primary key;
alter table department_detail drop foreign key emp_id;
alter table Employee alter column city drop default;
alter table department_detail modify dep_name varchar(45)  null;
alter table Employee rename to Employee_details;
select * from Employee_details;
