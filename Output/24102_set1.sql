
create database cseb;
use cseb;

/* Write SQL statements to (a) create the Authors and Books tables with appropriate
constraints (primary and foreign keys), and (b) insert at least 3 records into each table */

create table Authors (AuthorID int, FirstName varchar(30),LastName varchar(30),DateOfBirth date,Nationality varchar(30), primary key (AuthorID));
create table Books (BookID int, Title varchar(30),AuthorID int, Genre varchar(25),PublicationYear int, ISBN varchar(30),Publisher varchar(30), constraint foreign key(AuthorID) references Authors (AuthorID));
alter table Books add primary key (BookID);
INSERT INTO Authors (AuthorID, FirstName, LastName, DateOfBirth, Nationality) VALUES
(1, 'George', 'Orwell', '1903-06-25', 'British'),
(2, 'Jane', 'Austen', '1775-12-16', 'British'),
(3, 'Mark', 'Twain', '1835-11-30', 'American');
insert into Authors (AuthorID, FirstName, LastName, DateOfBirth, Nationality) values (4,'JK Rowling','Signapore','1845-09-11','Latin'),
(5,'Andrew Madrick','France','1843-04-11','French');
INSERT INTO Books (BookID, Title, AuthorID, Genre, PublicationYear, ISBN,
Publisher) VALUES
(1, '1984', 1, 'Dystopian', 1949, '9780451524935', 'Secker & Warburg'),
(2, 'Pride and Prejudice', 2, 'Romance', 1813, '9780141439518', 'T. Egerton'),
(3, 'Adventures of Huckleberry Finn', 3, 'Adventure', 1884, '9780486280615', 'Chatto &
Windus');
insert into Books  (BookID, Title, AuthorID, Genre, PublicationYear, ISBN,
Publisher) values (4, 'Harry Potter', 4, 'Horror', 1884, '9780486280615', 'Harry Publications');
insert into Books  (BookID, Title, AuthorID, Genre, PublicationYear, ISBN,
Publisher) values (5, 'Alice in wonderland', 5, 'Horror', 1986, '1234567898905', 'Alice Publications');

/* 	Add a new column named PageCount (of type INT) to the Books table to store the number of pages in each book */
alter table Books add column PageCount int;

/* Update the PageCount of the book with BookID = 3 to 350. */
update Books set PageCount = 350 where BookID = 3;

/* Delete all records from the Books table where the Genre is 'Horror' */
delete  from Books where Genre = "Horror";

/*Retrieve a list of all books along with the full name (FirstName + LastName) of their
authors using an INNER JOIN between the Books and Authors tables. */
select b.BookId,b.Title,a.AuthorId,a.FirstName,a.LastName from Books b inner join Authors a on b.AuthorID = a.AuthorID;

/* Write a query to list all authors and their books, including those authors who may not
have published any books. Use a LEFT JOIN. */
select b.BookId,b.Title,a.AuthorId,a.FirstName,a.LastName from Authors a left join Books b on b.AuthorID = a.AuthorID;

/* Retrieve all books and their corresponding author details, including books that may
not have a matching author record. Use a RIGHT JOIN */
select b.BookId,b.Title,a.AuthorId,a.FirstName,a.LastName from Authors a right join Books b on b.AuthorID = a.AuthorID;

/* Update the Nationality of all authors whose LastName is 'Smith' to 'British'. */
update Authors set Nationality = 'British' where LastName = 'Smith';

/* Remove all authors from the Authors table who have not published any books. Use a
subquery with NOT IN or a LEFT JOIN with IS NULL */
delete from Authors where AuthorID not in (select AuthorID from Books);

/* Modify the Authors table to add a new column Email of type VARCHAR(100) to
store the author’s email address. */
alter table Authors add column Email varchar(100);

drop table Authors, Books;

drop database cseb;