create Database IIT_College;
use IIT_college;
create table result (ROLL_NO int ,NAME varchar(50),AGE int,MARK float);
insert into result values(1,"ROCK",21,55.8);
insert into result values(2,"CENA",22,68.7);
insert into result values(3,"ROMAN",23,57.8);
insert into result values(4,"HHH",24,66.4);
select*from result;
update result 
set NAME ="BROKE"
where ROLL_NO= 4;
show keys from result;
ALTER TABLE result
ADD PRIMARY KEY (ROLL_NO);

