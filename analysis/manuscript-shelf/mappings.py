"""Optional OPenn maps. Keep PDF numbering if no verifiable match is available."""
from acquire import run, PENN
from collection import archive_ids

def job(book):
    coll = '0027' if book.startswith('cpp_') else '0001'
    return book+'/record.xml',f'{PENN}/Data/{coll}/{book}/data/{book}_TEI.xml',155,0
if __name__=='__main__':
    run([job(book) for book in archive_ids],3)
