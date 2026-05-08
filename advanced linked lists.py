"""
=========================================================
CHAPTER 9 - Advanced Linked Lists
Jawaban Lengkap: Exercise 9.4, 9.5, 9.6 & Programming Project 9.1
=========================================================
"""

# ==============================================================
# BAGIAN 1: NODE CLASS UNTUK DOUBLY LINKED LIST
# ==============================================================

class DListNode:
    """Node untuk Doubly Linked List (memiliki next dan prev)."""
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


# ==============================================================
# BAGIAN 2: EXERCISE 9.4
# Implementasi 4 operasi dasar untuk UNSORTED Doubly Linked List
# (traversal, search, insert, delete)
# ==============================================================

class UnsortedDoublyLinkedList:
    """
    Exercise 9.4: Unsorted Doubly Linked List
    Berisi 4 operasi dasar: traversal, search, insert, delete
    """

    def __init__(self):
        self.head = None
        self.tail = None

    # --- 1. TRAVERSAL (maju dari head ke tail) ---
    def traversal(self):
        """Menelusuri list dari depan ke belakang dan mencetak semua data."""
        print("Traversal (head -> tail):", end=" ")
        curNode = self.head
        while curNode is not None:
            print(curNode.data, end=" ")
            curNode = curNode.next
        print()

    # --- TRAVERSAL MUNDUR (dari tail ke head) ---
    def rev_traversal(self):
        """Menelusuri list dari belakang ke depan dan mencetak semua data."""
        print("Traversal (tail -> head):", end=" ")
        curNode = self.tail
        while curNode is not None:
            print(curNode.data, end=" ")
            curNode = curNode.prev
        print()

    # --- 2. SEARCH (mencari nilai tertentu) ---
    def search(self, target):
        """
        Mencari target di dalam list.
        Return True jika ditemukan, False jika tidak.
        """
        curNode = self.head
        while curNode is not None:
            if curNode.data == target:
                return True
            curNode = curNode.next
        return False

    # --- 3. INSERT (menambah node di akhir list) ---
    def insert(self, value):
        """
        Menambahkan node baru di akhir list (append).
        Mengatur link next dan prev dengan benar.
        """
        newNode = DListNode(value)

        if self.head is None:
            # List kosong: head dan tail menunjuk ke node baru
            self.head = newNode
            self.tail = newNode
        else:
            # Sambungkan node baru setelah tail
            newNode.prev = self.tail
            self.tail.next = newNode
            self.tail = newNode

    # --- 4. DELETE (menghapus node dengan nilai tertentu) ---
    def delete(self, target):
        """
        Menghapus node pertama yang memiliki nilai = target.
        Menangani 4 kasus: list kosong, node di depan, di tengah, di belakang.
        Return True jika berhasil dihapus, False jika tidak ditemukan.
        """
        if self.head is None:
            return False  # List kosong

        # Cari node yang akan dihapus
        curNode = self.head
        while curNode is not None and curNode.data != target:
            curNode = curNode.next

        if curNode is None:
            return False  # Data tidak ditemukan

        # Kasus 1: Node yang dihapus adalah satu-satunya node
        if curNode is self.head and curNode is self.tail:
            self.head = None
            self.tail = None

        # Kasus 2: Node yang dihapus adalah node paling depan (head)
        elif curNode is self.head:
            self.head = curNode.next
            self.head.prev = None

        # Kasus 3: Node yang dihapus adalah node paling belakang (tail)
        elif curNode is self.tail:
            self.tail = curNode.prev
            self.tail.next = None

        # Kasus 4: Node yang dihapus ada di tengah
        else:
            curNode.prev.next = curNode.next
            curNode.next.prev = curNode.prev

        return True


# ==============================================================
# BAGIAN 3: EXERCISE 9.5
# Delete node dari SORTED Doubly Linked List
# ==============================================================

class SortedDoublyLinkedList:
    """
    Exercise 9.5: Sorted Doubly Linked List
    Insert selalu menjaga urutan, dan delete menghapus node tertentu.
    """

    def __init__(self):
        self.head = None
        self.tail = None

    def insert(self, value):
        """Menyisipkan nilai baru ke posisi yang tepat agar tetap terurut."""
        newNode = DListNode(value)

        if self.head is None:
            # List kosong
            self.head = newNode
            self.tail = newNode

        elif value < self.head.data:
            # Sisip di depan
            newNode.next = self.head
            self.head.prev = newNode
            self.head = newNode

        elif value > self.tail.data:
            # Sisip di belakang
            newNode.prev = self.tail
            self.tail.next = newNode
            self.tail = newNode

        else:
            # Sisip di tengah: cari posisi yang tepat
            node = self.head
            while node is not None and node.data < value:
                node = node.next

            # Sambungkan node baru di antara node.prev dan node
            newNode.next = node
            newNode.prev = node.prev
            node.prev.next = newNode
            node.prev = newNode

    def delete(self, target):
        """
        Exercise 9.5: Menghapus node dengan nilai = target dari sorted list.
        Karena doubly linked, tidak perlu pointer pred terpisah.
        Return True jika berhasil, False jika tidak ditemukan.
        """
        if self.head is None:
            return False  # List kosong

        # Cari node target (bisa berhenti awal jika melewati nilai target)
        curNode = self.head
        while curNode is not None and curNode.data < target:
            curNode = curNode.next

        # Periksa apakah target ditemukan
        if curNode is None or curNode.data != target:
            return False  # Tidak ditemukan

        # Kasus 1: Satu-satunya node
        if curNode is self.head and curNode is self.tail:
            self.head = None
            self.tail = None

        # Kasus 2: Node paling depan
        elif curNode is self.head:
            self.head = curNode.next
            self.head.prev = None

        # Kasus 3: Node paling belakang
        elif curNode is self.tail:
            self.tail = curNode.prev
            self.tail.next = None

        # Kasus 4: Node di tengah (manfaat doubly: langsung akses prev!)
        else:
            curNode.prev.next = curNode.next
            curNode.next.prev = curNode.prev

        return True

    def traversal(self):
        """Cetak semua isi list dari depan ke belakang."""
        print("Sorted List:", end=" ")
        curNode = self.head
        while curNode is not None:
            print(curNode.data, end=" ")
            curNode = curNode.next
        print()


# ==============================================================
# BAGIAN 4: EXERCISE 9.6
# Delete node dari SORTED Singly Circular Linked List
# ==============================================================

class ListNode:
    """Node untuk Singly Linked List (hanya memiliki next)."""
    def __init__(self, data):
        self.data = data
        self.next = None


class SortedCircularLinkedList:
    """
    Exercise 9.6: Sorted Singly Circular Linked List
    listRef menunjuk ke node TERAKHIR dalam list.
    """

    def __init__(self):
        self.listRef = None  # Menunjuk ke node terakhir

    def insert(self, value):
        """Menyisipkan nilai baru ke posisi yang tepat agar tetap terurut."""
        newNode = ListNode(value)

        if self.listRef is None:
            # Kasus 1: List kosong
            self.listRef = newNode
            newNode.next = newNode  # Menunjuk ke dirinya sendiri

        elif value < self.listRef.next.data:
            # Kasus 2: Sisip di depan (sebelum node pertama)
            newNode.next = self.listRef.next
            self.listRef.next = newNode

        elif value > self.listRef.data:
            # Kasus 3: Sisip di belakang (setelah listRef)
            newNode.next = self.listRef.next
            self.listRef.next = newNode
            self.listRef = newNode  # Update listRef ke node baru

        else:
            # Kasus 4: Sisip di tengah
            predNode = self.listRef
            curNode = self.listRef.next
            done = self.listRef is None
            while not done:
                if curNode.data >= value:
                    break
                predNode = curNode
                curNode = curNode.next
                done = curNode is self.listRef

            newNode.next = curNode
            predNode.next = newNode

    def delete(self, target):
        """
        Exercise 9.6: Menghapus node dengan nilai = target.
        Harus menjaga loop circular tetap terjaga.
        Return True jika berhasil, False jika tidak ditemukan.
        """
        if self.listRef is None:
            return False  # List kosong

        # Gunakan predNode dan curNode untuk menemukan target
        predNode = self.listRef
        curNode = self.listRef.next
        done = False

        while not done:
            if curNode.data == target:
                # Target ditemukan!

                # Kasus 1: Hanya ada satu node
                if curNode is self.listRef and curNode.next is curNode:
                    self.listRef = None

                # Kasus 2: Node yang dihapus adalah listRef (node terakhir)
                elif curNode is self.listRef:
                    predNode.next = curNode.next
                    self.listRef = predNode

                # Kasus 3: Node lainnya (depan atau tengah)
                else:
                    predNode.next = curNode.next

                return True

            # Jika sudah melewati nilai target, berhenti (list terurut)
            if curNode.data > target:
                return False

            # Jika sudah satu putaran penuh, berhenti
            if curNode is self.listRef:
                done = True
            else:
                predNode = curNode
                curNode = curNode.next

        return False  # Tidak ditemukan

    def traversal(self):
        """Cetak semua isi circular list."""
        if self.listRef is None:
            print("Circular List: (kosong)")
            return

        print("Circular List:", end=" ")
        curNode = self.listRef.next  # Mulai dari node pertama
        done = False
        while not done:
            print(curNode.data, end=" ")
            done = curNode is self.listRef
            curNode = curNode.next
        print()


# ==============================================================
# BAGIAN 5: PROGRAMMING PROJECT 9.1
# Implementasi Lengkap EditBuffer Class (Text Editor Buffer)
# ==============================================================

class _EditBufferNode:
    """Node untuk doubly linked list di dalam EditBuffer."""
    def __init__(self, text):
        self.text = text   # Python list berisi karakter-karakter
        self.prev = None
        self.next = None


class EditBuffer:
    """
    Programming Project 9.1: Implementasi lengkap Edit Buffer ADT.
    Menggunakan doubly linked list of Python lists.
    Setiap node menyimpan satu baris teks sebagai list karakter.
    """

    def __init__(self):
        """Membuat buffer kosong dengan satu baris kosong (hanya newline)."""
        self._firstLine = _EditBufferNode(['\n'])
        self._lastLine = self._firstLine
        self._curLine = self._firstLine
        self._curLineNdx = 0  # Indeks baris saat ini
        self._curColNdx = 0   # Indeks kolom (posisi kursor dalam baris)
        self._numLines = 1
        self._insertMode = True

    # --- Info & Status ---

    def numLines(self):
        """Mengembalikan jumlah baris dalam buffer."""
        return self._numLines

    def numChars(self):
        """Mengembalikan jumlah karakter pada baris saat ini."""
        return len(self._curLine.text)

    def lineIndex(self):
        """Mengembalikan indeks baris saat ini (mulai dari 0)."""
        return self._curLineNdx

    def columnIndex(self):
        """Mengembalikan indeks kolom kursor saat ini (mulai dari 0)."""
        return self._curColNdx

    def setEntryMode(self, insert):
        """Mengatur mode input: True = insert, False = overwrite."""
        self._insertMode = insert

    def toggleEntryMode(self):
        """Mengganti mode input antara insert dan overwrite."""
        self._insertMode = not self._insertMode

    def inInsertMode(self):
        """Mengembalikan True jika mode saat ini adalah insert."""
        return self._insertMode

    def getChar(self):
        """Mengembalikan karakter pada posisi kursor saat ini."""
        return self._curLine.text[self._curColNdx]

    def getLine(self):
        """Mengembalikan isi baris saat ini sebagai string."""
        return "".join(self._curLine.text)

    # --- Pergerakan Kursor ---

    def moveUp(self, nlines):
        """Memindahkan kursor ke atas sebanyak nlines baris."""
        if nlines <= 0:
            return
        # Batasi agar tidak melewati baris pertama
        if self._curLineNdx - nlines < 0:
            nlines = self._curLineNdx

        for i in range(nlines):
            self._curLine = self._curLine.prev

        self._curLineNdx -= nlines
        # Sesuaikan posisi kolom jika baris baru lebih pendek
        if self._curColNdx >= self.numChars():
            self.moveLineEnd()

    def moveDown(self, nlines):
        """Memindahkan kursor ke bawah sebanyak nlines baris."""
        if nlines <= 0:
            return
        # Batasi agar tidak melewati baris terakhir
        maxDown = self._numLines - 1 - self._curLineNdx
        if nlines > maxDown:
            nlines = maxDown

        for i in range(nlines):
            self._curLine = self._curLine.next

        self._curLineNdx += nlines
        # Sesuaikan posisi kolom jika baris baru lebih pendek
        if self._curColNdx >= self.numChars():
            self.moveLineEnd()

    def moveDocHome(self):
        """Memindahkan kursor ke awal dokumen (baris pertama, kolom 0)."""
        self._curLine = self._firstLine
        self._curLineNdx = 0
        self._curColNdx = 0

    def moveDocEnd(self):
        """Memindahkan kursor ke akhir dokumen (baris terakhir, kolom 0)."""
        self._curLine = self._lastLine
        self._curLineNdx = self._numLines - 1
        self._curColNdx = 0

    def moveLeft(self):
        """Memindahkan kursor satu posisi ke kiri. Wrap ke baris sebelumnya."""
        if self._curColNdx == 0:
            if self._curLineNdx > 0:
                self.moveUp(1)
                self.moveLineEnd()
            # Jika sudah di awal dokumen, tidak bergerak
        else:
            self._curColNdx -= 1

    def moveRight(self):
        """Memindahkan kursor satu posisi ke kanan. Wrap ke baris berikutnya."""
        # Posisi terakhir baris adalah newline (\n)
        if self._curColNdx >= self.numChars() - 1:
            if self._curLineNdx < self._numLines - 1:
                self.moveDown(1)
                self.moveLineHome()
            # Jika sudah di akhir dokumen, tidak bergerak
        else:
            self._curColNdx += 1

    def moveLineHome(self):
        """Memindahkan kursor ke awal baris saat ini."""
        self._curColNdx = 0

    def moveLineEnd(self):
        """Memindahkan kursor ke akhir baris saat ini (sebelum newline)."""
        self._curColNdx = self.numChars() - 1

    # --- Modifikasi Buffer ---

    def _insertNode(self, afterNode, contents):
        """Helper: menyisipkan node baru setelah afterNode dengan isi contents."""
        newNode = _EditBufferNode(contents)
        newNode.prev = afterNode
        newNode.next = afterNode.next

        if afterNode.next is not None:
            afterNode.next.prev = newNode
        else:
            self._lastLine = newNode  # Node baru adalah yang terakhir

        afterNode.next = newNode
        self._numLines += 1
        return newNode

    def _removeNode(self, node):
        """Helper: menghapus node dari doubly linked list."""
        if node.prev is not None:
            node.prev.next = node.next
        else:
            self._firstLine = node.next  # Node pertama dihapus

        if node.next is not None:
            node.next.prev = node.prev
        else:
            self._lastLine = node.prev  # Node terakhir dihapus

        self._numLines -= 1

    def breakLine(self):
        """Memecah baris pada posisi kursor menjadi dua baris."""
        # Simpan teks setelah posisi kursor untuk baris baru
        nlContents = list(self._curLine.text[self._curColNdx:])
        # Hapus teks dari posisi kursor ke akhir, tambahkan newline
        del self._curLine.text[self._curColNdx:]
        self._curLine.text.append('\n')
        # Sisipkan baris baru setelah baris saat ini
        newLine = self._insertNode(self._curLine, nlContents)
        # Pindahkan kursor ke awal baris baru
        self._curLine = newLine
        self._curLineNdx += 1
        self._curColNdx = 0

    def deleteLine(self):
        """Menghapus seluruh baris saat ini."""
        if self._numLines == 1:
            # Jika hanya satu baris, reset ke baris kosong
            self._curLine.text = ['\n']
            self._curColNdx = 0
            return

        nodeToRemove = self._curLine

        if self._curLine is self._lastLine:
            # Pindah ke baris sebelumnya jika ini baris terakhir
            self._curLine = self._curLine.prev
            self._curLineNdx -= 1
        else:
            # Pindah ke baris berikutnya
            self._curLine = self._curLine.next

        self._curColNdx = 0
        self._removeNode(nodeToRemove)

    def truncateLine(self):
        """Menghapus semua karakter dari posisi kursor sampai akhir baris (tidak termasuk newline)."""
        del self._curLine.text[self._curColNdx:-1]  # Jaga newline di akhir
        if self._curColNdx >= self.numChars():
            self.moveLineEnd()

    def addChar(self, char):
        """Menambahkan karakter pada posisi kursor."""
        if char == '\n':
            self.breakLine()
        else:
            ndx = self._curColNdx
            if self.inInsertMode():
                # Insert mode: geser karakter berikutnya
                self._curLine.text.insert(ndx, char)
            else:
                # Overwrite mode: timpa karakter (kecuali newline)
                if self.getChar() == '\n':
                    self._curLine.text.insert(ndx, char)
                else:
                    self._curLine.text[ndx] = char
            self._curColNdx += 1

    def deleteChar(self):
        """Menghapus karakter pada posisi kursor."""
        if self.getChar() != '\n':
            # Hapus karakter biasa
            self._curLine.text.pop(self._curColNdx)
        else:
            # Menghapus newline = menggabungkan dengan baris berikutnya
            if self._curLine is self._lastLine:
                return  # Newline terakhir tidak bisa dihapus
            nextLine = self._curLine.next
            self._curLine.text.pop()          # Hapus newline di baris ini
            self._curLine.text.extend(nextLine.text)  # Gabungkan dengan baris berikutnya
            self._removeNode(nextLine)

    def ruboutChar(self):
        """Menghapus karakter sebelum kursor (seperti Backspace)."""
        if self._curColNdx == 0:
            if self._curLineNdx == 0:
                return  # Sudah di awal dokumen
            # Gabungkan baris ini dengan baris sebelumnya
            prevLine = self._curLine.prev
            newColNdx = len(prevLine.text) - 1  # Posisi sebelum newline
            prevLine.text.pop()                 # Hapus newline di baris sebelumnya
            prevLine.text.extend(self._curLine.text)  # Gabungkan
            nodeToRemove = self._curLine
            self._curLine = prevLine
            self._curLineNdx -= 1
            self._curColNdx = newColNdx
            self._removeNode(nodeToRemove)
        else:
            self._curColNdx -= 1
            self._curLine.text.pop(self._curColNdx)

    def deleteAll(self):
        """Menghapus seluruh isi buffer dan mereset ke kondisi awal."""
        self._firstLine = _EditBufferNode(['\n'])
        self._lastLine = self._firstLine
        self._curLine = self._firstLine
        self._curLineNdx = 0
        self._curColNdx = 0
        self._numLines = 1
        self._insertMode = True

    def printBuffer(self):
        """Helper: mencetak seluruh isi buffer (untuk debugging)."""
        print("-" * 40)
        node = self._firstLine
        lineNum = 0
        while node is not None:
            prefix = ">>> " if node is self._curLine else "    "
            content = "".join(node.text).replace('\n', '↵')
            print(f"{prefix}[{lineNum}] {content}")
            lineNum += 1
            node = node.next
        print(f"    Kursor: baris={self._curLineNdx}, kolom={self._curColNdx}")
        print("-" * 40)


# ==============================================================
# DEMO & UJI COBA SEMUA BAGIAN
# ==============================================================

def demo_separator(title):
    print(f"\n{'='*55}")
    print(f"  {title}")
    print(f"{'='*55}")


if __name__ == "__main__":

    # -------------------------------------------------------
    # DEMO EXERCISE 9.4: Unsorted Doubly Linked List
    # -------------------------------------------------------
    demo_separator("EXERCISE 9.4: Unsorted Doubly Linked List")

    udll = UnsortedDoublyLinkedList()
    print("\n[Insert] 50, 20, 80, 10, 60")
    for val in [50, 20, 80, 10, 60]:
        udll.insert(val)

    udll.traversal()
    udll.rev_traversal()

    print("\n[Search] 80:", udll.search(80))   # True
    print("[Search] 99:", udll.search(99))     # False

    print("\n[Delete] 80 (tengah):")
    udll.delete(80)
    udll.traversal()

    print("\n[Delete] 50 (head):")
    udll.delete(50)
    udll.traversal()

    print("\n[Delete] 60 (tail):")
    udll.delete(60)
    udll.traversal()

    # -------------------------------------------------------
    # DEMO EXERCISE 9.5: Sorted Doubly Linked List Delete
    # -------------------------------------------------------
    demo_separator("EXERCISE 9.5: Sorted Doubly Linked List - Delete")

    sdll = SortedDoublyLinkedList()
    print("\n[Insert terurut] 21, 37, 46, 58, 74")
    for val in [21, 37, 46, 58, 74]:
        sdll.insert(val)

    sdll.traversal()

    print("\n[Delete] 46 (tengah):")
    sdll.delete(46)
    sdll.traversal()

    print("\n[Delete] 21 (head):")
    sdll.delete(21)
    sdll.traversal()

    print("\n[Delete] 74 (tail):")
    sdll.delete(74)
    sdll.traversal()

    print("\n[Delete] 99 (tidak ada):", sdll.delete(99))

    # -------------------------------------------------------
    # DEMO EXERCISE 9.6: Sorted Circular Linked List Delete
    # -------------------------------------------------------
    demo_separator("EXERCISE 9.6: Sorted Circular Linked List - Delete")

    scll = SortedCircularLinkedList()
    print("\n[Insert terurut] B, G, K, T, V")
    for val in ["B", "G", "K", "T", "V"]:
        scll.insert(val)

    scll.traversal()

    print("\n[Delete] K (tengah):")
    scll.delete("K")
    scll.traversal()

    print("\n[Delete] B (depan):")
    scll.delete("B")
    scll.traversal()

    print("\n[Delete] V (belakang/listRef):")
    scll.delete("V")
    scll.traversal()

    print("\n[Delete] Z (tidak ada):", scll.delete("Z"))

    # -------------------------------------------------------
    # DEMO PROJECT 9.1: Edit Buffer
    # -------------------------------------------------------
    demo_separator("PROJECT 9.1: Edit Buffer (Text Editor)")

    buf = EditBuffer()
    print("\n[Buffer awal - kosong]")
    buf.printBuffer()

    # Ketik teks "Hello"
    print("\n[Ketik: 'Hello']")
    for ch in "Hello":
        buf.addChar(ch)
    buf.printBuffer()

    # Pindah ke awal, ketik baris baru
    print("\n[Tekan Enter - breakLine]")
    buf.addChar('\n')
    for ch in "World":
        buf.addChar(ch)
    buf.printBuffer()

    # Test moveUp
    print("\n[moveUp(1) - naik satu baris]")
    buf.moveUp(1)
    buf.printBuffer()

    # Test moveDown
    print("\n[moveDown(1) - turun satu baris]")
    buf.moveDown(1)
    buf.printBuffer()

    # Test deleteChar
    print("\n[deleteChar - hapus 'd' di 'World']")
    buf.moveLineEnd()  # Ke akhir "World"
    buf.deleteChar()   # Hapus 'd'
    buf.printBuffer()

    # Test ruboutChar (Backspace)
    print("\n[ruboutChar - hapus 'l' (Backspace)]")
    buf.ruboutChar()
    buf.printBuffer()

    # Test deleteLine
    print("\n[deleteLine - hapus baris saat ini]")
    buf.deleteLine()
    buf.printBuffer()

    # Test deleteAll
    print("\n[deleteAll - reset seluruh buffer]")
    buf.deleteAll()
    buf.printBuffer()

    print("\n[Selesai! Semua exercise berhasil dijalankan.]")