#  Atelier Django – Authentification & Gestion de Profil

**Réalisé par:**
* Oumaima Belhaddad
  
##  Description

Ce projet consiste à intégrer un **système d’authentification complet** dans une application Django e-commerce existante.
Il permet de gérer :

* l’inscription
* la connexion
* la déconnexion
* la gestion du profil utilisateur
* la protection des pages sensibles 

---

##  Objectifs

* Utiliser le système d’authentification intégré de Django
* Créer une application `accounts`
* Implémenter des pages sécurisées
* Manipuler les sessions utilisateurs
* Ajouter des fonctionnalités avancées (édition profil, mot de passe)

---

##  Architecture du projet

<img width="358" height="878" alt="image" src="https://github.com/user-attachments/assets/3574fe46-1934-4186-abf8-2add2ac54c77" />


---

##  Fonctionnalités implémentées

###  Authentification

* Inscription utilisateur
* Connexion
* Déconnexion
* Redirection automatique

---

###  Profil utilisateur

* Affichage des informations :

  * username
  * email
  * statut (staff, admin)

---

###  Protection des pages

Utilisation de :

```python
@login_required
```

---

##  Fonctionnalités ajoutées (hors atelier)

###  Modification des informations utilisateur

#### Formulaire (`forms.py`)

```python
class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email']
```

#### Vue

```python
@login_required
def profile_edit(request):
    ...
```

#### Résultat :

✔ L’utilisateur peut modifier ses infos

---

###  Changement du mot de passe

Utilisation de :

```python
PasswordChangeView
```

#### URL

```python
path('password-change/', PasswordChangeView.as_view(), name='password_change')
```

#### Fonctionnement :

* ancien mot de passe
* nouveau mot de passe
* confirmation

✔ sécurisé automatiquement par Django

---

## Résultats 
###  Liste des produits

<img width="1852" height="880" alt="image" src="https://github.com/user-attachments/assets/3db7611a-84cd-40c8-9b02-880157f9b849" />


---

###  Détail d’un produit

<img width="1586" height="777" alt="image" src="https://github.com/user-attachments/assets/f230b077-8683-4793-b707-fb61436a981a" />

---

###  Page d’inscription

<img width="1590" height="836" alt="image" src="https://github.com/user-attachments/assets/2257a7b4-bc9a-4b26-9f48-1767568580d3" />

---

###  Page de connexion

<img width="1771" height="697" alt="image" src="https://github.com/user-attachments/assets/45ce86da-3a3f-4528-8ea5-8e845e1aebfe" />

---

###  Page profil

<img width="1500" height="757" alt="image" src="https://github.com/user-attachments/assets/d6ebf1e6-f254-4683-8471-8da432514818" />

---

###  Modification du profil

<img width="1487" height="635" alt="image" src="https://github.com/user-attachments/assets/1b2f8b68-1dbf-4878-b33f-13908ec808d8" />

---

###  Changement de mot de passe

<img width="1450" height="792" alt="image" src="https://github.com/user-attachments/assets/466a79d0-c528-483d-bd18-d970e4248a94" />


---

###  Interface admin

<img width="1913" height="667" alt="image" src="https://github.com/user-attachments/assets/bb5e4e5b-7cf5-4439-8802-86770be37bd9" />

---

##  Tests réalisés

* Création de compte 
* Connexion 
* Accès profil
* Protection des pages 
* Modification profil 
* Changement mot de passe 


